# Slice 111B — Live Codex delivery acceptance

## Inspected implementation

Reviewed the repository policy pointer, `docs/slices/slice_109_summary.md`, `docs/slices/slice_110_summary.md`, `runtime/handy_bridge.py`, `runtime/handy_control.py`, `tests/test_direct.py`, `tests/test_v094_pipeline.py`, and `tests/test_v097_control.py`. The existing HTTP route is `murmur-codex`. `handy_bridge.py` only advertises that model when startup supplied `--codex-thread`; it then uses the existing `codex queue --thread … --message …` invocation. Its successful response means CLI acceptance, with `execution_confirmed` false. No queue code or installed application files were changed.

## Session and running bridge

The read-only Codex task listing identified this active conversation as session `01a286cd-d466-7a72-ab99-374d461565d5`. Reading that exact thread confirmed the current Slice 111B work order.

The running bridge is PID 34716 at `C:\Users\User\AppData\Local\Programs\Murmur\MurmurBridge\MurmurBridge.exe`. Its full command line contains only the executable path and no arguments. A read-only `GET http://127.0.0.1:7335/v1/models` returned seven routes: `murmur-plain`, `murmur-speech`, `murmur-distill`, `murmur-slang`, `murmur-murmur`, `murmur-skills`, and `murmur-direct`. It did not advertise `murmur-codex`.

## Live test outcome

**Not submitted.** The destination session is established, but the running bridge is not configured for Codex delivery. No HTTP request was sent to `murmur-codex`; no Codex queue acceptance, session receipt, or execution occurred. This avoids bypassing the required Murmur delivery path and avoids changing the running bridge.

Minimum owner action: at a planned bridge startup when replacing the current process is acceptable, start the existing MurmurBridge with `--port 7335 --codex-thread 01a286cd-d466-7a72-ab99-374d461565d5` (plus any needed existing CLI executable/WSL options). Confirm that `/v1/models` then advertises `murmur-codex`. The owner can then request this one-time test through Murmur's `/v1/chat/completions` using model `murmur-codex` and the exact acknowledgement-only message from the work order. Do not send it until the route is advertised. A successful HTTP response and `murmur_delivery.status=accepted` establish HTTP handling and CLI queue acceptance only; receipt and execution must be verified from the intended Codex session separately.

## Automated tests

- `python -m unittest discover -s tests -p test_direct.py -k queue -v` — **3 passed** (mocked CLI transport).
- `python -m unittest discover -s tests -p test_v094_pipeline.py -k codex_http -v` — **1 passed** (mocked queue through the bridge HTTP handler).
- `python -m unittest discover -s tests -p test_v097_control.py -k review_and_queue -v` — **1 passed** (existing control regression).

No source defect was demonstrated; no source repair was made.

## Acceptance limits

HTTP processing, CLI queue acceptance, intended-session receipt, and session execution are separate outcomes. For this attempt: HTTP delivery was **NOT ATTEMPTED**, CLI acceptance was **NOT ESTABLISHED**, session receipt was **NOT ESTABLISHED**, and execution/acknowledgement was **NOT ESTABLISHED**. Mocked tests do not count as live delivery evidence. The installed Handy and MurmurBridge processes were not stopped, restarted, or modified.
