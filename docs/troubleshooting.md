# Troubleshooting

### A tool is missing

Run these commands in the same shell as Codex.

```bash
command -v python3 node npm npx git codex agy grok
python3 --version
node --version
codex mcp get agy
codex mcp get grok
```

Check CODEX_HOME, restart Codex, then inspect /mcp. Existing server names
are preserved even if disabled or pointing to an old checkout.
A GUI launch may have a different PATH. Start Codex from your signed-in shell
to compare. A missing tomllib means Python 3.11 or newer is required.

### A bridge starts but gives no answer

Run agy or grok interactively to finish sign-in. For a live smoke test,
ask Codex to send each provider only “Reply OK” and retrieve the AGY result.
This uses your provider accounts. The bundled AGY bridge respects CLI permissions.
A job that needs interactive approval may stall. Send a self-contained excerpt
for plan-mode analysis and let Codex handle local changes.

For Grok's first launch, check GitHub and npm connectivity. The pinned npx
command in config/mcp.toml may need time to build. Recheck before retrying
a request that could have side effects.

### Uninstall reports an edited file

The uninstaller checks file contents against pipefolk/installed.json before
making changes. Save a private copy of your current edits outside the managed
directory. For a pre-existing file, copy its original from pipefolk/backup/
back to the matching path under CODEX_HOME. For a newly installed file,
move it outside CODEX_HOME. Run ./uninstall.sh again, then merge your own
edits back. Never share backups of config.toml.

### Installation was interrupted

If pipefolk/installed.json exists, use ./uninstall.sh to recover before retrying.
If the reserved directory exists without a manifest, inspect and move it
aside first. Close other config editors during setup. A dry run validates
the target configuration without downloading packages or testing logins.
