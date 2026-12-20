# Following a request through Pipefolk

Codex is the Director. The [routing rules](../AGENTS.md) and skills guide
its decisions. There is no background scheduler. A typo fix can stay entirely local.

| Phase | What Codex does |
| --- | --- |
| [Plan](../skills/director-plan/SKILL.md) | Define observable success, owners and dependencies. Wait for approval on complex work unless already authorized. |
| [Dispatch](../skills/director-dispatch/SKILL.md) | Send independent questions together. Assign one writer per file. |
| [State](../skills/director-state/SKILL.md) | Record decisions and job IDs in project-local state.md and .tasks/. Keep them private and out of commits. |
| [Verify](../skills/director-verify/SKILL.md) | Check suggestions against source, run targeted tests and report gaps. |

## Example handoff

For a retry bug, Codex could give Grok this short prompt.

```text
src/client.ts retryRequest. Timeout retries twice. Propose regression test.
Keep public API. Return smallest diff. No writes.
```

Codex includes the relevant source excerpt. A path alone doesn't give a remote
model access to your checkout. For independent review, Codex sends Gemini
the contract and diff via `agy_run` with low effort and plan mode, records
the job ID, and retrieves the answer with `agy_result`. The bridge starts
jobs under `~/gemini-work` by default. A working directory is not a sandbox.

Grok uses `grok_ask` with the CLI backend. That backend supports web search.
Native X search requires the API backend. If unavailable, the Director should
report the limitation. See the [backend guide](https://github.com/libraz/grok-mcp#backends).

## Tune the setup

Edit AGENTS.md in this checkout before installing to change routing.
The Director uses [UltraCave](../skills/ultracave/SKILL.md) for compact tool
prompts and normal English for final replies. [Caveman](../skills/caveman/SKILL.md)
also references [MegaCave](../skills/megacave/SKILL.md), so both aliases ship.
These are Markdown instructions only. The upstream runtime and hooks are optional.

The installer expands the AGY path in [the MCP template](../config/mcp.toml).
It keeps Codex's default tool approval behavior. Existing server definitions
retain their own permissions and settings.
