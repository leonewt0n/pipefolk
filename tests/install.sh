#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ ${1:-} != --isolated ]]; then
    exec python3 - <<'PYTHON'
import subprocess, tempfile
with tempfile.TemporaryDirectory() as folder:
    subprocess.run(["bash", "tests/install.sh", "--isolated", folder], check=True)
PYTHON
fi
tmp=${2:?temporary path required}
export npm_config_cache="${npm_config_cache:-$HOME/.npm}"
export HOME="$tmp/home" CODEX_HOME="$tmp/codex home"
mkdir -p "$HOME" "$CODEX_HOME"
./install.sh --dry-run
test ! -e "$CODEX_HOME/pipefolk"
./install.sh
test -f "$CODEX_HOME/skills/ultracave/SKILL.md"
test -f "$CODEX_HOME/skills/director-plan/agents/openai.yaml"
codex mcp get agy | grep -F 'server.mjs'
codex mcp get grok | grep -F 'libraz/grok-mcp'
node "$CODEX_HOME/pipefolk/agy/server.mjs" <<'JSON' | grep -q agy_run
{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}
JSON
./install.sh
./uninstall.sh
test ! -e "$CODEX_HOME/config.toml"
test ! -e "$CODEX_HOME/AGENTS.md"
printf '[mcp_servers.agy]\ncommand = "custom"\n# keep' > "$tmp/config"
cp "$tmp/config" "$CODEX_HOME/config.toml"
echo 'existing rules' > "$CODEX_HOME/AGENTS.md"
mkdir -p "$CODEX_HOME/skills/director-plan"
echo custom > "$CODEX_HOME/skills/director-plan/SKILL.md"
./install.sh
cp "$CODEX_HOME/AGENTS.md" "$tmp/installed"
echo edit >> "$CODEX_HOME/AGENTS.md"
if ./uninstall.sh; then exit 1; fi
cp "$tmp/installed" "$CODEX_HOME/AGENTS.md"
./uninstall.sh
cmp "$tmp/config" "$CODEX_HOME/config.toml"
grep -qx custom "$CODEX_HOME/skills/director-plan/SKILL.md"
grep -qx 'existing rules' "$CODEX_HOME/AGENTS.md"
printf '[broken' > "$CODEX_HOME/config.toml"
if ./install.sh 2>/dev/null; then exit 1; fi
test ! -e "$CODEX_HOME/pipefolk"
grep -Fx '[broken' "$CODEX_HOME/config.toml"
echo 'Installation tests passed'
