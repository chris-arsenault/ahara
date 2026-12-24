# Voltaflora projects and MP3 export

For a Voltaflora request, look for `render_mp3` in the active tools and read its
arguments. Connection names vary. A Seedbank connection may expose only catalog
tools. If the renderer is missing, say which operations are available and which
connection the musician needs. Keep permission failures, document errors and
file transfer failures distinct.

## Choose the source

- **Existing take.** Pass the accessible Seedbank `id_or_slug` directly. For
  edits, first request `get_item` with `include_text` enabled and keep the original.
- **Unsaved or revised take.** Use the full Voltaflora 1 text as `agent_text`.
  Run `validate_document` on it, check `valid`, `kind` and `metrics`, then correct
  any line errors and revalidate. Render the exact text that passed.
- **Renderer check.** When asked to test export without a saved item, the
  `sequencers` topic of `get_guide` includes **Self-playing groove** under
  **Music that plays itself**. Use the complete project inside the code fence.

A new render accepts exactly one source. A `project` plays the arrangement.
A patch, effect or kit uses an audition phrase. Rendering leaves the catalog
unchanged. Use `create_item` only for a requested Seedbank copy and keep it
private unless the musician asks to share it.

## Preview, listen and deliver

1. For an audition, call `render_mp3` with the source and `mode: "preview"`.
   Find the audio block in `content`. Play it directly or decode its base64
   `data` once to MP3 bytes. The preview covers at most ten seconds. Use it to
   judge the opening and balance. It covers the whole performance only when
   the piece fits that window. Check later transitions on the full take.
2. For the arrangement or selected loop, use `mode: "download"` with the same
   source. The limit is five minutes. If the response says `rendering`, retain
   `renderId`. On hosts that support it, call `render_mp3` with **only**
   `render_id` set to that value until ready or failed. If the host lacks that
   argument, report the pending job instead of starting another export.
3. Read the result from `structuredContent.result`, `structuredContent` or the
   direct response, as exposed by the host. Retrieve `downloadUrl` as binary
   audio before `expiresInSeconds` elapses (normally 15 minutes). Keep the link
   private and out of durable notes. If transfer is unavailable, give the
   requester the live link and identify what remains unsaved. For an expired
   link, collect the completed job again if possible. Otherwise request a
   fresh download of the same source.
4. Decode the delivered file, compare its duration with the intended section
   and the returned `seconds`, then [listen in context](../SKILL.md#listen-in-context).
   Check the actual handoff file for truncation, silence or a broken loop.
   Decoding an MP3 to WAV preserves the MP3's quality limits. For later
   rebalancing, keep separate aligned takes of the parts.

## When the arrangement needs work

Before editing, consult `get_guide`, `list_modules`, `get_module_reference`,
`list_categories` and `list_tags`. Check the [agent guide](https://voltaflora.ahara.io/agent-guide.md)
for syntax and the [module reference](https://voltaflora.ahara.io/agent-reference.md)
for socket names, signal types and control ranges.

- A project holds up to four instruments, one `sketch` (Sequence) and an
  optional kit. A sketch spans up to 16 bars. For longer cues, render sections
  or parts and assemble the recordings in an editor. When stretching sustained
  takes, preserve pitch and recheck the joins.
- Change hits in `drums` and pad sounds or balance in `kit`. An `eu` sequencer
  can also trigger a drum directly.
- Zero written notes can be intentional. With `Playback generator`, check
  `Generate` for pitch and gate bindings or an event source. Also check direct
  rack triggers. Audition the result before diagnosing silence.
- For a seeded `turing` phrase through `quant`, keep the seed and settings.
  Setting `turing.Change` to zero locks the pattern. Listen across all chord
  changes before choosing the take.
