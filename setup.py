"""Install a reversible Codex overlay. Requires Python 3.11+."""
import argparse
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib

ROOT = Path(__file__).resolve().parent
HOME = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").resolve()
DATA = HOME / "pipefolk"
MANIFEST = DATA / "installed.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with temp:
            temp.write(data)
            temp.flush()
            os.fsync(temp.fileno())
        os.replace(temp.name, path)
    finally:
        Path(temp.name).unlink(missing_ok=True)


def restore():
    if not MANIFEST.is_file():
        raise SystemExit("No Pipefolk installation recorded.")
    entries = json.loads(MANIFEST.read_text())
    for name, record in entries.items():
        path = HOME / name
        if not path.resolve().is_relative_to(HOME) or path.resolve() != path:
            raise SystemExit(f"Unsafe target {path}")
        current = digest(path.read_bytes()) if path.exists() else None
        if current not in (record["before"], record["after"]):
            raise SystemExit(f"Edited since installation. Reconcile first: {path}")
        if record["before"] and digest((DATA / "backup" / name).read_bytes()) != record["before"]:
            raise SystemExit(f"Backup changed: {name}")
    for name, record in entries.items():
        path = HOME / name
        if record["before"]:
            atomic(path, (DATA / "backup" / name).read_bytes())
        else:
            path.unlink(missing_ok=True)
            if name.startswith("skills/"):
                for parent in path.parents:
                    if parent == HOME / "skills" or not parent.exists() or any(parent.iterdir()):
                        break
                    parent.rmdir()
    shutil.rmtree(DATA)
    print("Pipefolk removed. Original files restored.")


def install(dry):
    if MANIFEST.exists():
        print("Already installed. Run uninstall.sh before switching versions.")
        return
    if DATA.exists():
        raise SystemExit(f"Reserved directory already exists: {DATA}")
    changes = {}
    for folder in sorted((ROOT / "skills").iterdir()):
        if not folder.is_dir():
            continue
        dest = HOME / "skills" / folder.name
        if dest.exists() or (Path.home() / ".agents/skills" / folder.name).exists():
            print("Keep existing skill", folder.name)
            continue
        for src in folder.rglob("*"):
            if src.is_file() and src.suffix in (".md", ".yaml"):
                changes[dest / src.relative_to(folder)] = src.read_bytes()

    agents = HOME / "AGENTS.md"
    old = agents.read_bytes() if agents.exists() else b""
    rules = (ROOT / "AGENTS.md").read_bytes()
    if rules.strip() not in old:
        changes[agents] = old + (b"\n\n" if old else b"") + rules

    config = HOME / "config.toml"
    original = config.read_bytes() if config.exists() else b""
    servers = tomllib.loads(original.decode()).get("mcp_servers", {})
    updated = original
    template = (ROOT / "config/mcp.toml").read_text()
    server = DATA / "agy/server.mjs"
    expected = tomllib.loads(template)["mcp_servers"]
    blocks = re.split(r"(?m)(?=^\[mcp_servers\.\w+\])", template)[1:]
    if len(blocks) != len(expected):
        raise SystemExit("Expected one simple TOML header per server")
    for block in blocks:
        name, = tomllib.loads(block)["mcp_servers"]
        if name in servers:
            print("Keep existing MCP server", name)
            continue
        block = block.replace('"@AGY_SERVER@"', json.dumps(str(server), ensure_ascii=False))
        updated += ("\n" + block + "\n").encode()
    if updated != original:
        tomllib.loads(updated.decode())
        changes[config] = updated
    for path in changes:
        if path.resolve() != path:
            raise SystemExit(f"Refusing symlink target: {path}")
        print("Update" if path.exists() else "Create", path)
    if "agy" not in servers:
        print("Install AGY bridge", server)
    if not changes:
        print("Already configured. No changes needed.")
        return
    if dry:
        return
    for tool in ("codex", "node", "npm", "npx", "git", "agy", "grok"):
        if not shutil.which(tool):
            raise SystemExit(f"Missing command: {tool}")
    subprocess.run(["node", "-e", "process.exit(+process.versions.node.split('.')[0] < 20 ? 1 : 0)"], check=True)
    DATA.mkdir(parents=True, mode=0o700)
    try:
        if "agy" not in servers:
            shutil.copytree(ROOT / "bridges/agy", server.parent,
                            ignore=shutil.ignore_patterns("node_modules"))
            subprocess.run(["npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund"],
                           cwd=server.parent, check=True)
        for notice in (ROOT / "skills").glob("*"):
            if notice.is_file():
                shutil.copy(notice, DATA)
        records = {}
        for path, data in changes.items():
            name = str(path.relative_to(HOME))
            before = None
            if path.exists():
                backup = path.read_bytes()
                atomic(DATA / "backup" / name, backup)
                before = digest(backup)
            records[name] = dict(before=before, after=digest(data))
        atomic(MANIFEST, json.dumps(records, indent=2).encode())
        for path, data in changes.items():
            atomic(path, data)
    except BaseException:
        if MANIFEST.exists():
            restore()
        else:
            shutil.rmtree(DATA)
        raise
    print("Installed. Restart Codex and inspect /mcp.")


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "uninstall"])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if DATA.is_symlink():
        parser.error("Pipefolk directory is a symlink")
    if args.action == "install":
        install(args.dry_run)
    elif args.dry_run:
        parser.error("--dry-run only applies to install")
    else:
        restore()
