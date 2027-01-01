import importlib.util
import io
import json
import os
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock


MODULE_PATH = Path(__file__).with_name("report.py")
SPEC = importlib.util.spec_from_file_location("engineering_report", MODULE_PATH)
REPORT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REPORT)


class ReportNormalizationTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        REPORT.ARTIFACT_ROOT = self.root
        os.environ["GITHUB_REPOSITORY"] = "chris-arsenault/example"
        os.environ["GITHUB_WORKSPACE"] = "/home/runner/work/example/example"

    def tearDown(self):
        self.tempdir.cleanup()

    def test_normalizes_job_checks_and_timing(self):
        result = REPORT.normalize_jobs(
            [
                {
                    "name": "ci",
                    "conclusion": "success",
                    "started_at": "2026-08-10T12:00:00Z",
                    "completed_at": "2026-08-10T12:00:05Z",
                    "steps": [
                        {
                            "name": "Test frontend",
                            "conclusion": "success",
                            "started_at": "2026-08-10T12:00:01Z",
                            "completed_at": "2026-08-10T12:00:04Z",
                        }
                    ],
                }
            ]
        )
        self.assertEqual(result["duration_seconds"], 5)
        self.assertTrue(result["test_passed"])
        self.assertEqual(result["checks"][0]["duration_ms"], 3000)

    def test_parses_junit_and_lcov(self):
        report_dir = self.root / "frontend" / "coverage"
        report_dir.mkdir(parents=True)
        (report_dir / "junit.xml").write_text(
            '<testsuites><testsuite name="frontend" tests="4" failures="1" '
            'errors="0" skipped="1" time="1.25"/></testsuites>'
        )
        (report_dir / "lcov.info").write_text(
            "SF:/home/runner/work/example/example/frontend/src/example.ts\n"
            "DA:1,1\nDA:2,0\nBRDA:1,0,0,1\nBRDA:2,0,1,-\n"
            "end_of_record\n"
        )

        suites = REPORT.parse_junit_reports()
        coverage = REPORT.parse_lcov_reports()
        self.assertEqual(suites[0]["passed"], 2)
        self.assertEqual(suites[0]["duration_ms"], 1250)
        self.assertEqual(coverage[0]["path"], "frontend/src/example.ts")
        self.assertEqual(coverage[0]["line_rate"], 0.5)
        self.assertEqual(coverage[0]["branch_rate"], 0.5)

    def test_normalizes_qlty_contract(self):
        quality_dir = self.root / ".ahara-ci-report" / "quality"
        quality_dir.mkdir(parents=True)
        source_dir = self.root / "src"
        source_dir.mkdir()
        (source_dir / "lib.rs").write_text("fn work() {\n    println!(\"ok\");\n}\n")
        (quality_dir / "metadata.json").write_text(
            json.dumps({"qlty_version": "0.641.0", "status": "complete"})
        )
        (quality_dir / "files.json").write_text(
            json.dumps(
                {
                    "stats": [
                        {
                            "name": "lib.rs",
                            "fullyQualifiedName": "src/lib.rs",
                            "path": "src/lib.rs",
                            "kind": "COMPONENT_TYPE_FILE",
                            "language": "LANGUAGE_RUST",
                            "files": 1,
                            "functions": 1,
                            "lines": 12,
                            "codeLines": 10,
                            "complexity": 3,
                            "cyclomatic": 4,
                        }
                    ]
                }
            )
        )
        (quality_dir / "functions.json").write_text(
            json.dumps(
                {
                    "stats": [
                        {
                            "name": "work",
                            "fullyQualifiedName": "work",
                            "path": "src/lib.rs",
                            "kind": "COMPONENT_TYPE_FUNCTION",
                            "language": "LANGUAGE_RUST",
                            "lines": 8,
                            "codeLines": 7,
                            "complexity": 3,
                            "cyclomatic": 4,
                        },
                        {
                            "name": "helper",
                            "fullyQualifiedName": "helper",
                            "path": "src/lib.rs",
                            "kind": "COMPONENT_TYPE_FUNCTION",
                            "language": "LANGUAGE_RUST",
                            "lines": 2,
                            "codeLines": 2,
                            "complexity": 1,
                            "cyclomatic": 1,
                        }
                    ]
                }
            )
        )
        (quality_dir / "findings.json").write_text(
            json.dumps(
                [
                    {
                        "tool": "qlty",
                        "driver": "duplication",
                        "ruleKey": "similar-code",
                        "message": "Similar code",
                        "level": "LEVEL_MEDIUM",
                        "language": "LANGUAGE_RUST",
                        "category": "CATEGORY_DUPLICATION",
                        "effortMinutes": 10,
                        "value": 4,
                        "location": {
                            "path": "src/lib.rs",
                            "range": {"startLine": 2, "endLine": 5},
                        },
                        "partialFingerprints": {"function.name": "work"},
                        "properties": {"structural_hash": "abc"},
                    },
                    {
                        "tool": "qlty",
                        "driver": "structure",
                        "ruleKey": "return-statements",
                        "message": "Too many returns",
                        "level": "LEVEL_LOW",
                        "language": "LANGUAGE_RUST",
                        "category": "CATEGORY_STRUCTURE",
                        "effortMinutes": 5,
                        "location": {
                            "path": "src/lib.rs",
                            "range": {"startLine": 7, "endLine": 8},
                        },
                        "partialFingerprints": {"function.name": "helper"},
                    },
                    {
                        "tool": "qlty",
                        "driver": "structure",
                        "ruleKey": "function-complexity",
                        "message": "Function with high complexity: work",
                        "level": "LEVEL_MEDIUM",
                        "language": "LANGUAGE_RUST",
                        "category": "CATEGORY_STRUCTURE",
                        "effortMinutes": 15,
                        "value": 3,
                        "location": {
                            "path": "src/lib.rs",
                            "range": {"startLine": 1, "endLine": 3},
                        },
                        "partialFingerprints": {"function.name": "work"},
                    },
                ]
            )
        )

        quality = REPORT.normalize_quality()
        self.assertEqual(quality["aggregates"]["files"], 1)
        self.assertEqual(quality["aggregates"]["functions"], 2)
        self.assertEqual(quality["aggregates"]["debt_minutes"], 30)
        self.assertEqual(quality["files"][0]["duplicated_lines"], 4)
        self.assertEqual(quality["findings"][0]["start_line"], 2)
        functions = {item["symbol"]: item for item in quality["functions"]}
        self.assertEqual(functions["work"]["start_line"], 1)
        self.assertIsNone(functions["helper"]["start_line"])
        self.assertNotIn("sources", quality)
        self.assertEqual(len(quality["functions"][0]["metric_key"]), 64)

    def test_disambiguates_same_line_colliding_findings(self):
        quality_dir = self.root / ".ahara-ci-report" / "quality"
        quality_dir.mkdir(parents=True)
        (quality_dir / "metadata.json").write_text(
            json.dumps({"qlty_version": "0.641.0", "status": "complete"})
        )
        (quality_dir / "files.json").write_text(json.dumps({"stats": []}))
        (quality_dir / "functions.json").write_text(json.dumps({"stats": []}))
        (quality_dir / "findings.json").write_text(
            json.dumps(
                [
                    {
                        "tool": "qlty",
                        "driver": "structure",
                        "ruleKey": "boolean-logic",
                        "message": "Complex binary expression",
                        "level": "LEVEL_MEDIUM",
                        "language": "LANGUAGE_TYPESCRIPT",
                        "category": "CATEGORY_STRUCTURE",
                        "effortMinutes": 5,
                        "location": {
                            "path": "frontend/src/views/desk.ts",
                            "range": {
                                "startLine": 219,
                                "endLine": 219,
                                "startByte": 8266,
                                "endByte": 8281,
                            },
                        },
                    },
                    {
                        "tool": "qlty",
                        "driver": "structure",
                        "ruleKey": "boolean-logic",
                        "message": "Complex binary expression",
                        "level": "LEVEL_MEDIUM",
                        "language": "LANGUAGE_TYPESCRIPT",
                        "category": "CATEGORY_STRUCTURE",
                        "effortMinutes": 5,
                        "location": {
                            "path": "frontend/src/views/desk.ts",
                            "range": {
                                "startLine": 219,
                                "endLine": 219,
                                "startByte": 8288,
                                "endByte": 8300,
                            },
                        },
                    },
                ]
            )
        )

        quality = REPORT.normalize_quality()
        fingerprints = [item["fingerprint"] for item in quality["findings"]]
        self.assertEqual(len(fingerprints), 2)
        self.assertEqual(len(set(fingerprints)), 2)

    def test_main_does_not_upload_quality_sources(self):
        quality_dir = self.root / ".ahara-ci-report" / "quality"
        quality_dir.mkdir(parents=True)
        source_dir = self.root / "src"
        source_dir.mkdir()
        (source_dir / "lib.rs").write_text("fn work() {}\n")
        (quality_dir / "metadata.json").write_text(
            json.dumps({"qlty_version": "0.641.0", "status": "complete"})
        )
        (quality_dir / "files.json").write_text(
            json.dumps(
                {
                    "stats": [
                        {
                            "name": "lib.rs",
                            "fullyQualifiedName": "src/lib.rs",
                            "path": "src/lib.rs",
                            "kind": "COMPONENT_TYPE_FILE",
                            "language": "LANGUAGE_RUST",
                            "lines": 1,
                            "codeLines": 1,
                            "complexity": 1,
                            "cyclomatic": 1,
                        }
                    ]
                }
            )
        )
        (quality_dir / "functions.json").write_text(
            json.dumps(
                {
                    "stats": [
                        {
                            "name": "work",
                            "fullyQualifiedName": "work",
                            "path": "src/lib.rs",
                            "kind": "COMPONENT_TYPE_FUNCTION",
                            "language": "LANGUAGE_RUST",
                            "lines": 1,
                            "codeLines": 1,
                            "complexity": 1,
                            "cyclomatic": 1,
                        }
                    ]
                }
            )
        )
        (quality_dir / "findings.json").write_text(
            json.dumps(
                [
                    {
                        "tool": "qlty",
                        "driver": "structure",
                        "ruleKey": "return-statements",
                        "message": "Too many returns",
                        "level": "LEVEL_LOW",
                        "language": "LANGUAGE_RUST",
                        "category": "CATEGORY_STRUCTURE",
                        "effortMinutes": 5,
                        "location": {
                            "path": "src/lib.rs",
                            "range": {"startLine": 1, "endLine": 1},
                        },
                    }
                ]
            )
        )

        posts = []
        env = {
            "GITHUB_REPOSITORY": "chris-arsenault/example",
            "GITHUB_RUN_ID": "42",
            "GITHUB_REF_NAME": "main",
            "GITHUB_SHA": "abc123",
            "GITHUB_WORKFLOW": "CI",
            "GITHUB_SERVER_URL": "https://github.com",
            "GITHUB_EVENT_NAME": "push",
        }
        with (
            mock.patch.dict(os.environ, env, clear=False),
            mock.patch.object(REPORT, "github_jobs", return_value=[]),
            mock.patch.object(
                REPORT,
                "post_json",
                side_effect=lambda path, payload: posts.append((path, payload)),
            ),
        ):
            REPORT.main()

        batch_kinds = [
            payload["kind"] for path, payload in posts if path == "/api/ci/batch"
        ]
        self.assertEqual(
            batch_kinds,
            ["quality_files", "quality_functions", "quality_findings"],
        )
        self.assertNotIn("quality_sources", batch_kinds)

    def test_post_batches_respects_reduced_max_batch_bytes(self):
        sent = []
        items = [
            {
                "fingerprint": f"fp-{idx}",
                "path": f"src/file_{idx}.ts",
                "message": "x" * 200_000,
            }
            for idx in range(4)
        ]

        with mock.patch.object(
            REPORT, "post_json", side_effect=lambda path, payload: sent.append(payload)
        ):
            REPORT.post_batches("quality_findings", "scan_id", "1:qlty", items)

        self.assertEqual(len(sent), 2)
        for payload in sent:
            raw = json.dumps(payload, separators=(",", ":")).encode()
            self.assertLessEqual(len(raw), REPORT.MAX_BATCH_BYTES)

    def test_post_json_reports_rejected_endpoint_without_retrying_4xx(self):
        os.environ["WEBHOOK_URL"] = "https://ci.services.ahara.io"
        os.environ["INGEST_TOKEN"] = "test-token"
        error = urllib.error.HTTPError(
            "https://ci.services.ahara.io/api/ci/batch",
            403,
            "Forbidden",
            {},
            io.BytesIO(b'{"error":"blocked"}'),
        )

        with mock.patch.object(
            REPORT.urllib.request, "urlopen", side_effect=error
        ) as urlopen:
            with self.assertRaisesRegex(
                RuntimeError,
                r'POST /api/ci/batch failed: HTTP 403: \{"error":"blocked"\}',
            ):
                REPORT.post_json("/api/ci/batch", {"kind": "quality_files"})

        self.assertEqual(urlopen.call_count, 1)

    def test_post_json_retries_5xx_errors(self):
        os.environ["WEBHOOK_URL"] = "https://ci.services.ahara.io"
        os.environ["INGEST_TOKEN"] = "test-token"

        def make_error(*_args, **_kwargs):
            raise urllib.error.HTTPError(
                "https://ci.services.ahara.io/api/ci/batch",
                502,
                "Bad Gateway",
                {},
                io.BytesIO(b"<html>502</html>"),
            )

        with (
            mock.patch.object(
                REPORT.urllib.request, "urlopen", side_effect=make_error
            ) as urlopen,
            mock.patch.object(REPORT.time, "sleep") as sleep_mock,
        ):
            with self.assertRaisesRegex(
                RuntimeError,
                r"POST /api/ci/batch failed: HTTP 502: <html>502</html>",
            ):
                REPORT.post_json("/api/ci/batch", {"kind": "quality_files"})

        self.assertEqual(urlopen.call_count, 3)
        self.assertEqual(sleep_mock.call_count, 2)


if __name__ == "__main__":
    unittest.main()
