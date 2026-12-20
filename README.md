<div align="center">

# ┌─ Pipefolk ─┐

**Three models. One working tree. One Director.**

[Quickstart](#quickstart) · [How it works](docs/architecture.md) · [Troubleshooting](docs/troubleshooting.md) · [Routing rules](AGENTS.md)

</div>

```text
                         You
                          │
                   Codex · Director
                  plan / route / QA
                          │
          ┌───────────────┼───────────────┐
          │               │               │
     AGY · Gemini       Codex           Grok
     read + review    edit + test    debug + research
          │               │               │
          └───────────────┼───────────────┘
                          │
                  One verified diff
```

Pipefolk gives Codex a team through two Model Context Protocol (MCP) servers.
Ask for a change in plain English. Codex can send a focused question to Grok,
ask Gemini to challenge the approach, then check their suggestions against
your checkout. Codex owns the final diff.

## Quickstart

Use macOS or Linux with Bash, Git, Python 3.11+, Node.js 20+, npm and npx.
Install and sign into the **codex**, **agy** (Antigravity) and **grok** CLIs
first. Run each from the shell you'll use to launch Codex. Grok uses
`grok login`. Provider usage limits and charges still apply.

From the repository root, review the [instructions](AGENTS.md) and preview the changes.

```bash
./install.sh --dry-run
./install.sh
codex mcp list
```

Restart Codex and open `/mcp`. Look for **agy** and **grok**.
The first Grok launch downloads and builds a pinned GitHub package.
Try this in a project you trust.

> Find a small bug in the parser. Ask Grok for a failing test and Gemini for an
> independent review of the edge cases. Show me the plan before editing.
> After approval, apply the smallest fix and run the tests.

## What lands on disk

The installer targets `$CODEX_HOME` (default `~/.codex`). These rules apply
across projects using that home. To try a separate setup, export
`CODEX_HOME="$HOME/.codex-pipefolk"` before installing and keep it set
when launching Codex or uninstalling. A new home may need a new login.

| Path | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Appends Director routing to existing instructions |
| [config.toml](config/mcp.toml) | Adds missing server names and keeps existing definitions |
| [skills/](skills/) | Four Director skills plus Caveman, UltraCave and MegaCave |
| [pipefolk/agy/](bridges/agy/) | Local Node bridge with locked npm dependencies |
| pipefolk/backup/ | Private copies of files changed by the installer |

Existing skill directories in the target or `~/.agents/skills` win.
Pipefolk leaves your other MCP servers alone. It installs no shell hooks.
The bridges can send prompts to external providers. Review excerpts before
sharing sensitive code. Keep the private backup directory out of version control.

## Remove or upgrade

Run `./uninstall.sh` from this checkout. It checks managed files before
restoring their original contents. Keep personal files outside the reserved
`$CODEX_HOME/pipefolk` directory, which is deleted on removal.
To upgrade, uninstall first, update the checkout, then install again.
[Resolve edited files safely](docs/troubleshooting.md).

## Under the hood

Run `./tests/install.sh` to exercise setup in a temporary home. It uses
the real Codex CLI and npm. No model prompts are sent by the test.

The [AGY bridge](https://github.com/velime/agy-gemini-mcp/tree/8caa5b599cb6299063d08f50ee1226c8bd50879a)
is bundled under its [MIT license](bridges/agy/LICENSE) with the permission bypass removed.
[Grok MCP](https://github.com/libraz/grok-mcp/tree/150444589fd2c8969454c875cc26ed5997d68c21)
runs through npx. The three voice skills come from
[Caveman v4.0.1](https://github.com/JuliusBrussee/caveman/tree/v4.0.1)
([Apache 2.0](skills/LICENSE.caveman), [notices](skills/NOTICE.caveman), [prior MIT terms](skills/LICENSE-MIT)).
