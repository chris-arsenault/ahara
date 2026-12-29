# CI/CD Workflow Guide

> **AUDIENCE**: AI agents setting up CI for platform projects.

## Shared Reusable Workflow

All standard projects use the shared reusable workflow at `ahara/.github/workflows/ci.yml`. The caller workflow is minimal:

```yaml
name: CI/CD

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch:

permissions:
  id-token: write
  contents: read
  actions: read
  # Add packages: write for GHCR publication.

jobs:
  ci:
    uses: chris-arsenault/ahara/.github/workflows/ci.yml@main
    with:
      rust_extra_ci_commands: |
        ./scripts/run-backend-integration-tests.sh
    secrets: inherit
```

### Execution and ownership

Most callers can omit `with:`. Preview the jobs and archives for local callers
with literal inputs. These commands read the working trees and execute no
caller scripts.

```bash
python3 scripts/preview-ci.py ../vellum-and-vector
python3 scripts/preview-ci.py --main ../vellum-and-vector ../ahara-infra
```

The shared workflow has five jobs.

| Job | Responsibility |
| --- | --- |
| `plan` | Run governance and browser discovery, validate the manifest, and select the required tasks and release archives. |
| `ci` | Run the selected tasks in parallel on read-only checkouts. Each task owns its tooling, cache, checks and outputs. Every selected task must pass. |
| `deploy` | On enabled main builds, restore every required archive into a fresh checkout, check the branch head inside the deployment lock, then perform writes. |
| `quality` | Run Qlty independently. Analysis failure does not block deployment. |
| `report` | Collect job timings, per-task JUnit and LCOV, and quality results after success or failure. |

The planner selects Rust lint, instrumented library tests, Linux release,
frontend, individual browser engines, Android, Python, Terraform format,
Compose validation and Nix tasks as applicable. A missing browser suite
creates no matrix entries. A failed detection or failed engine blocks
deployment. Pull requests and `deploy: false` keep all applicable checks and
omit deployment products. The frontend still builds its prerequisites.

Builds may finish out of order. Only deployment uses the repository deploy
lock. A superseded build skips shared writes. A successful run alone does
not prove a deployment occurred. Check the deploy steps for the intended SHA.

### Pull-based releases

For appliances that poll Git, set `with.release_branch` to `release` or
`node-release` on the shared workflow call and grant that call `contents: write`.
Other callers omit the input and keep read access. The final deployment step
checks `main` again under the deployment lock and fast-forwards the specified
branch to the deployed commit. A failed push fails deployment. Engineering
reporting runs afterward and can fail independently. Publish this shared
workflow before updating callers to pass the input.

### Rust build products and reuse

Each runner owns one target tree. Rustfmt and Clippy run together. Coverage
uses `cargo llvm-cov --release --lib`. A Linux release builds the declared
executables in one Cargo invocation. Native-only projects use Cargo. A mixed
Lambda and Docker build uses Cargo Lambda with a generic x86-64 CPU target
for all its binaries. This requires compatible Linux runtimes and release
profiles. The LAN binary inherits the Lambda release settings. Only the
declared Lambda bootstraps and binary copies in Docker contexts are deployed.

`rust_extra_ci_commands` runs once at the repository root before frontend
setup, or as its own task when there is no frontend. List generated files
or directories in `rust_extra_ci_artifacts`, one per line. A command without
declared outputs always runs. Browser engine builds can use
`rust_extra_toolchain: nightly-YYYY-MM-DD` in `platform.yml` when using
`build-std`. The hook owns installation and must reuse restored tools. CI
caches the pinned toolchain, sources and this runner's target tree together.

`rust_result_inputs` lists tracked repository paths, one per line. Include
all source, manifests, lockfiles, build scripts, configuration and test data
that determine the results. Omit this input for builds that depend on the
commit SHA or external state. Dependency caching remains automatic.
With complete inputs the Rust action checks an exact result key before
restoring compiler dependencies. It keys lint, coverage, Linux outputs and
generated prerequisites independently using tracked paths and contents,
the manifest, build implementation, runner image, relevant tools and outputs.
Telemetry adoption and shared-crate checks always run when configured.

For independent products, `platform.yml` may narrow the common inputs using
`rust_result_excludes`. Only exclude a path if that task cannot read it,
including via build scripts and embedded resources. Paths are literal files
or subtrees. For example, an integration fixture outside the production
source tree can change without invalidating either release build.

```yaml
rust_result_excludes:
  linux: [crates/app/tests]
  extra: [crates/app/tests]
```

Check the job summary for result reuse and dependency cache hits. Measure
push-to-deployment time, the longest required task, queue delay and total
runner minutes separately. Parallel jobs can increase runner consumption.

### Deployment inputs

Each producer uploads a separate archive with its original paths and modes.
The default web outputs are `dist/` or `build/` in the selected package,
plus generated `dist-*` directories, `build/site-internal` and Rust
`target/lambda-layers` when present. For custom web layouts, list the
required repository-relative paths in `deploy_artifacts`, one per line.
Rust outputs already have an owner through `rust_artifacts`. Every explicitly
listed path must exist after assembly. Do not rely on tools, dependencies
or temporary files from another job.

Android builds the unsigned APK in CI and signs it during publication.
Python packaging uses `scripts/build-lambda.sh` and carries `.cache/lambda.zip`
or the package's `dist/` directory. A mixed project with Rust Lambdas and
no Python packaging script runs Python checks only. Migrations, Terraform,
image publication, Komodo and dashboard updates run in the deploy job.

Two optional deployment inputs cover projects using a local shared-module
checkout or explicit public Terraform values:

- `terraform_patterns_ref`: full lowercase commit SHA of `ahara-tf-patterns`,
  checked out at `.ahara-tf-patterns` before Terraform deployment. Default empty
  leaves existing remote module sources unchanged. Ignore this directory in Git.
- `terraform_variables`: JSON object of Terraform values, passed through a
  generated temporary `.tfvars.json` file. Default `{}` preserves existing
  variables. Do not put secrets in this workflow input.

### What it does NOT do

- .NET builds (use a custom workflow)
- Custom matrix strategies beyond the standard browser engines (e.g., websites' multi-app typecheck)
- Custom deploy flows requiring secrets beyond OIDC_ROLE and STATE_BUCKET

---

## platform.yml

Every project must have a `platform.yml` in the repo root:

```yaml
project: <name> # Project key (reporting, concurrency groups, migrations)
prefix: <prefix> # AWS resource prefix (usually same as project)
stack: # Declares which lint/build/deploy steps to run
  - rust # cargo clippy, rustfmt, cargo-lambda build
  - typescript # pnpm eslint, tsc, pnpm build
  - python # ruff check, ruff format, scripts/build-lambda.sh
  - terraform # terraform fmt, terraform apply
  - vendor # third-party/upstream-image Compose config validation
  - nix # docker-build of ci/Dockerfile.check: flake evaluate + VM tests
rust_dir: backend # Optional source-root override when auto-detection is ambiguous
typescript_dir: apps/web # Optional source-root override for repos with several package.json files
python_dir: backend # Optional Python package root; defaults to the Rust directory
python_source_dir: src/ # Optional Ruff target relative to python_dir; defaults to src/
browser_tests: # Optional overrides; test:browser is detected automatically
  engines: [chromium, firefox, webkit]
  runtime: container # Use host for repository-owned Docker/backend harnesses
  artifacts: [apps/web/test-results/, apps/web/playwright-report/]
migrations: db/migrations # Optional — enables run-migrations step
truenas: true # Optional — enables Docker + Komodo deploy
truenas_images: false # Optional — skip GHCR image build for upstream-image Compose stacks
truenas_compose_path: compose.yaml # Optional — Compose file path for TrueNAS deploy
truenas_compose_check_paths: # Optional — additional Compose files to lint
  - compose.yaml
truenas_roles_anywhere: # Optional — AWS identities for TrueNAS workloads
  backup:
    env_prefix: AWS_RA_BACKUP
images: # Optional — multi-image TrueNAS deploy
  - api # Builds api/Dockerfile → ghcr.io/.../project/api:sha
  - web # Builds web/Dockerfile → ghcr.io/.../project/web:sha
content_addressed_images: # Optional — skip rebuilding when the component tree is unchanged
  - toolset # Must also be in images; must not receive rust binaries
rust_artifacts: # Required if 'rust' in stack — explicit declaration of build outputs
  lambdas: # Cargo bin names; built via cargo-lambda → target/lambda/<bin>/bootstrap (terraform consumes)
    - my-lambda
  binaries: # Cargo bin → image dir mapping; built via cargo build → <image>/dist/<bin> (docker consumes)
    - { bin: my-server, image: backend }
observability: # Optional — deploy product-owned Grafana dashboards after the app deploys
  dashboards:
    path: observability/dashboards
    folder_uid: my-product
    folder_title: My Product
    prune: true
```

Only include stack components your project actually has. The shared workflow skips steps for missing components.

### Browser test contract

Keep browser scenarios, fixtures, test-runner configuration, temporary server
lifecycle and concurrency settings in the product repository. The shared runner
does not parse Playwright or Vitest configuration. Instead, the detected
TypeScript package exposes these scripts:

| Script                | Execution                                                                                                    |
| --------------------- | ------------------------------------------------------------------------------------------------------------ |
| `test:browser`        | Required to enable detection; runs in the declared runtime for every engine                                  |
| `test:browser:verify` | Optional independent host-side checks; runs once, in the first configured engine job                         |
| `build`               | Required when `test:release` exists; runs on the host before production journeys, including on pull requests |
| `test:release`        | Optional production journeys; runs in the same declared runtime for every engine                             |

Each browser script receives `CI=1` and `BROWSER=chromium`, `firefox` or `webkit`.
The repository maps `BROWSER` into its test runner's engine selection. Its default
unit-test command must continue to exclude browser/release projects under CI
unless explicitly selected. Any browser, prerequisite, build or production-test
failure blocks deployment. The remaining matrix entries run to completion.
Each engine job has its own checkout. Engine-specific preparation belongs in
`test:browser`; the one-time verification hook does not share files between jobs.

The runtime resolves the installed `playwright` package, directly or through
`@playwright/test`, and uses the official `v<version>-noble` image. Browsers and
their OS libraries are already installed; the small shared image adds pnpm
version declared by the selected package or workspace (10.29.3 when neither
declares one). Tests run as the runner user with the repository bind-mounted, and the
temporary container is removed on exit. Servers started by browser scripts or
runner configuration should run inside that container and be cleaned up by the
tests. No application credentials are injected into the browser container.

`browser_tests.engines` optionally narrows the default three-engine matrix.
`browser_tests.artifacts` optionally replaces the default `test-results/` and
`playwright-report/` paths under the detected package directory; paths are
repository-relative and uploaded after failure as well as success, for seven
days. Declare only generated test output. Set `browser_tests: false` to explicitly
opt out. Declaring a browser capability without a `test:browser` script, or
supplying invalid settings, fails detection instead of silently bypassing tests.

For PDFree, `test:browser:verify` runs its native PDF encryption/signature
verifiers, while the browser and production scripts adapt `BROWSER` to Vitest.
Its independent PDF tools remain product-owned rather than part of the shared
browser image.

`browser_tests.runtime` defaults to `container`. Set it to `host` when the test
harness needs Docker, a Rust toolchain or other runner-owned services. Host mode
installs the selected engine and its system libraries through the repository's
Playwright CLI, then runs the same package scripts on the runner. Each job owns
its application startup and cleanup; the shared workflow does not replace real
backend fixtures with browser mocks.

Repositories with custom deployment or credential-scoped test workflows can
reuse the full `browser-tests` action with their own configuration, or reuse
only environment setup after their normal Node, pnpm and dependency steps:

```yaml
- name: Prepare browser runtime
  uses: chris-arsenault/ahara/.github/actions/browser-runtime@main
  with:
    directory: .
    engine: chromium
    runtime: host
- name: Test repository journeys
  run: make e2e E2E_INSTALL_BROWSER=0
```

Existing browser caches, backend services, environments and fixture credentials
remain owned by that workflow. A custom deploy job must depend on its browser
job; sharing browser setup alone does not establish that dependency.

Publish the shared workflow and actions before product migrations that remove
repository-owned browser jobs. Callers reference `@main`, so the shared
implementation must be available before those migrations land.

Validate the shared contract and runtime locally from the Ahara repository:

```bash
python3 .github/actions/browser-config/test_config.py
python3 .github/tests/test_workflow_config.py
python3 .github/actions/report-build/test_report.py
node --test .github/actions/browser-runtime/run.test.mjs
```

`rust_artifacts` is mandatory whenever `rust` is in `stack`. Use
`rust_artifacts: {}` for Rust code with no deployable artifacts. Declare Lambda names under
`lambdas` and Docker executable destinations under `binaries`.

When `truenas: true` without `images`, a single image is built from the repo root. When `images` is present, each entry is a component directory containing its own `Dockerfile`, pushed to `ghcr.io/chris-arsenault/{project}/{component}:{sha}`.

`content_addressed_images` names images (a subset of `images`) whose build is skipped when nothing in the component directory changed. The workflow tags such images with the git tree hash of their directory (`:t-<tree>`); when that tag already exists in GHCR, it re-points `:{sha}` and `:latest` at the existing image instead of building. Consumers keep pulling `:{sha}` exactly as before — only the image _content_ stops churning. This is only valid for self-contained components: the tree hash covers tracked files in the component directory and nothing else, so an image that receives CI-injected artifacts (any `rust_artifacts.binaries` target) is rejected at config time.

`truenas: true` means the repo deploys to TrueNAS through Komodo. Set `truenas_images: false` when that Komodo stack uses upstream images directly and the repo owns only Compose/config files. The workflow deploys the Compose file named by `truenas_compose_path` (default `compose.yaml`), validates every path in `truenas_compose_check_paths`, reads `secret-paths.yml`, and deploys through Komodo, but skips Docker Buildx and GHCR pushes. Use `stack: [vendor]` for these third-party/upstream-image repos. See [TRUENAS-DEPLOY.md](TRUENAS-DEPLOY.md) for full details.

`truenas_roles_anywhere` declares IAM Roles Anywhere identities for TrueNAS services. For each entry, the shared deploy workflow injects the workload id, its role ARN, and the public Roles Anywhere discovery values using `env_prefix`, and expects app Terraform to create the matching role with the shared `machine-role` module. No secret is injected: the trust appliance issues to ids declared in its site policy, so the container enrolls unattended and renews itself with the certificate it holds from then on. See [AWS Access from TrueNAS Services](TRUENAS-DEPLOY.md#aws-access-from-truenas-services).

`observability.dashboards` lets a product repo own its dashboard JSON without
redeploying Grafana. The source files live in the product repo, usually
`observability/dashboards/*.json`; each dashboard JSON must have a stable
Grafana `uid` and `title`. On `main`, the shared workflow validates the JSON
and invokes the platform Grafana dashboard deploy Lambda, which reads the
Grafana service-account token from SSM and upserts dashboards into the shared
Grafana instance. Set `prune: true` to delete previously managed dashboards in
that folder when they are removed from source.

The Lambda expects a Grafana service-account token in SSM at
`/ahara/observability/grafana-dashboard-deployer-token`. The token should have
enough Grafana permissions to create/update folders and dashboards. Product
repos never receive this token; they only get permission to invoke the deploy
Lambda.

Any repo that declares `observability.dashboards` must have the
`grafana-dashboard-deploy` policy module attached to its deployer role in
`ahara-infra`; otherwise CI will fail when it tries to read the deployer
function name or invoke the Lambda.

---

## Standard Project Layout

The shared workflow auto-detects source directories from the filesystem. Set
`rust_dir` or `typescript_dir` in `platform.yml` when a repository contains
more than one candidate at the same depth.

- **Rust**: finds the shallowest `Cargo.toml` (typically `backend/`)
- **TypeScript**: finds the shallowest `package.json` outside `node_modules` and backend dirs (typically `frontend/`)
- **Python**: uses `python_dir`, then the Rust directory, falling back to a root `pyproject.toml` when needed. Ruff defaults to `src/`
- **Terraform**: always `infrastructure/terraform/`

Typical layout:

```
<project>/
  backend/               # Rust workspace OR Python package
    Cargo.toml
    src/
  frontend/              # TypeScript/React SPA
    package.json
    pnpm-lock.yaml
    eslint.config.js
    src/
  infrastructure/
    terraform/
  platform.yml
  Makefile
  CLAUDE.md
  .github/workflows/ci.yml
```

Directory names are not hardcoded — the workflow finds `Cargo.toml` and `package.json` wherever they live. The convention of `backend/` and `frontend/` is recommended but not required.

**Other conventions:**

- TypeScript uses pnpm (not npm)
- The `Makefile` has a `ci` target that mirrors the shared workflow's lint/test steps

---

## Makefile

Every project must have a `Makefile` with a `ci` target. Run `make ci` before committing.

Example for a Rust + TypeScript + Terraform project:

```makefile
.PHONY: ci lint typecheck terraform-fmt-check

ci: lint typecheck terraform-fmt-check

lint:
	cd backend && cargo clippy -- -D warnings
	cd backend && cargo fmt -- --check
	cd frontend && pnpm exec eslint .

typecheck:
	cd frontend && pnpm exec tsc --noEmit

terraform-fmt-check:
	terraform fmt -check -recursive infrastructure/terraform/
```

---

## Step Naming Convention

The shared `report-build` action records every GitHub Actions step and classifies lint and test outcomes by name prefix. Custom workflows must follow this convention:

- Steps starting with **`Lint`** are counted as lint (e.g., `Lint clippy`, `Lint eslint`, `Lint terraform`)
- Steps starting with **`Test`** are counted as test (e.g., `Test core`, `Test frontend`)

The report action queries the GitHub API for step status and duration. It also parses downloaded JUnit and LCOV artifacts when present.

---

## Governance Check

The `governance-check` action runs as the first step in CI. It reads `platform.yml` and validates:

- If using the shared reusable workflow: **auto-passes** (all steps are guaranteed)
- If using a custom workflow: checks that step names matching the declared stack exist

This prevents drift — if someone removes a lint step, CI fails immediately.

---

## Qlty and Engineering Reporting

The shared workflow runs Qlty CLI 0.641.0 from a checksum-verified release. It records:

- file and function complexity, cyclomatic complexity, LOC, and cohesion;
  function locations come only from Qlty's exact `function-complexity` ranges,
  never from an unrelated smell in the same function
- duplication and structural findings with exact source ranges
- estimated remediation effort
- immutable analyzed source, deduplicated by repository, commit, and path
- GitHub check status and duration
- JUnit suite counts and duration
- LCOV line and branch coverage by file

Commit `.qlty/qlty.toml` when a repository needs exclusions or test patterns. Repositories without one use the shared maintainability-only baseline. The scan does not enable Qlty security plugins; Opengrep remains the SAST system.

Qlty is non-blocking. A failed analyzer run is stored with `status = failed`, while completed scans become available in the `Ahara Engineering Quality` Grafana dashboard. The report job sends size-bounded batches to the existing CI ingest Lambda, which writes to the `ahara_engineering_quality` tenant on TrueNAS PostgreSQL. The custom Grafana source panel reads retained source through the read-only datasource, so it needs no Git-host credential and always renders the exact analyzed commit.

Qlty metrics cover C, C++, C#, Go, Java, JavaScript, Kotlin, PHP, Python, Ruby, Rust, Swift, TypeScript, and VB.NET. Unsupported stacks still report checks, tests, and coverage.

### Initial cutover and Sonar retirement

Publish and apply the Qlty, database, ingestion, and Grafana changes separately from the staged Sonar retirement changes below. The first infrastructure rollout preserves the existing RDS `ci_builds` history. Terraform provisions the `ahara_engineering_quality` tenant on the existing TrueNAS PostgreSQL service, invokes `ahara-ci-history-migrate` against a repeatable-read snapshot, and only then switches `ci-ingest` to the new tenant. A second idempotent invocation runs after the Lambda update to copy reports written during the first pass. Both invocations verify every source `run_id`; compare the `ci_history_pre_cutover` and `ci_history_post_cutover` Terraform outputs and require `source_rows == verified_rows` before accepting the cutover. Keep the RDS source table until the new dashboard and at least one post-cutover CI report have been verified.

Retire Sonar AWS resources only after the migrated history, dashboard, source panel, and a post-cutover CI report are verified. First apply the destruction configuration in `nas-sonarqube` while that repository still has its OIDC secrets and deployer role. Require a subsequent no-change plan for `projects/nas-sonarqube.tfstate`; this removes its Cognito client, SSM parameters, CI-token Lambda, and Lambda IAM resources without touching TrueNAS.

Then retire the Ahara-owned Sonar wiring in two `ahara-infra` applies. The first apply removes the reverse-proxy route, WAF upload exception, token-Lambda invocation permission, TrueNAS database registration, GitHub Actions repository secrets, and OIDC trust for `nas-sonarqube`. The temporary `project_nas_sonarqube` module declaration must remain for that apply because its child GitHub provider is required to destroy the repository secrets recorded in state. After those secrets are absent from the plan and state, delete `infrastructure/terraform/control/project-nas-sonarqube.tf` and apply again to remove the remaining deployer role, policies, and permissions boundary.

The TrueNAS Sonar application, its Compose/Komodo stack, and its persistent data are not managed by this rollout. Remove them separately from the `nas-sonarqube` service after the Qlty dashboard is accepted.

---

## Custom Deploy

For projects that can't use standard deploy, set `deploy: false`:

```yaml
jobs:
  ci:
    uses: chris-arsenault/ahara/.github/workflows/ci.yml@main
    with:
      deploy: false
    secrets: inherit

  deploy:
    if: github.ref == 'refs/heads/main'
    needs: [ci]
    runs-on: ubuntu-latest
    steps:
      # ... custom deploy steps ...
```

The shared workflow handles lint, tests, Qlty, and engineering reporting. Only deploy is custom.

---

## Shared Actions Reference

| Action                       | Purpose                                                             |
| ---------------------------- | ------------------------------------------------------------------- |
| `ci-plan`                    | Resolves the task matrix and required archives                      |
| `ci-rust`                    | Runs one Rust task with isolated caches                            |
| `ci-frontend`                | Installs dependencies and runs frontend lint and type checks       |
| `ci-python`, `ci-android`, `ci-nix` | Own their stack-specific builds and checks                  |
| `ci-product`                 | Packages one task's deliverables for deployment                     |
| `publish-fdroid`, `apply-terraform`, `publish-images` | Perform gated release operations      |
| `collect-engineering-report` | Pinned Qlty maintainability scan and report artifacts               |
| `report-build`               | Normalizes and ingests checks, tests, coverage, and Qlty output     |
| `governance-check`           | Validates workflow against platform.yml stack                       |
| `browser-config`             | Detects browser scripts and validates engine/artifact settings      |
| `browser-tests`              | Runs browser scripts in the declared container or host runtime      |
| `browser-runtime`            | Sets up the matching container or explicit host browser environment |
| `run-migrations`             | Upload and run database migrations                                  |
| `deploy-truenas`             | Docker + Komodo deploy for TrueNAS services                         |
| `deploy-grafana-dashboards`  | Deploy product-owned Grafana dashboards through the shared Lambda   |
