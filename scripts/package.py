"""Build both customer archives from the same committed workflow."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL_FILES = (
    "SKILL.md", "agents/openai.yaml", "references/kontext.md",
    "references/zakazky.md", "references/pudorysy.md", "references/kalibrace.md",
)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def main():
    commit = git("rev-parse", "HEAD").decode().strip()

    def source(path):
        return git("show", f"{commit}:{path}")

    manifest = source("plugin.json")
    version = json.loads(manifest)["version"]
    if not re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", version):
        raise ValueError("Expected a numeric release version")
    shared = {path: source(f"skills/gridlux/{path}") for path in SKILL_FILES}
    if f'  version: "{version}"' not in shared["SKILL.md"].decode().split("---", 2)[1].splitlines():
        raise ValueError("Skill and plugin versions differ")

    directory = ROOT / "dist" / commit
    directory.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for client in ("codex", "chatgpt-work"):
        work = client == "chatgpt-work"
        prefix = "skills/gridlux/" if work else "gridlux/"
        entries = {prefix + path: body for path, body in shared.items()}
        if work:
            entries["plugin.json"] = manifest
            entries[prefix + "agents/openai.yaml"] += b'\npolicy:\n  products: ["CHAT"]\n'
        archive = directory / f"gridlux-{client}-{version}.zip"
        with ZipFile(archive, "w") as bundle:
            for path, data in sorted(entries.items()):
                entry = ZipInfo(path)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                bundle.writestr(entry, data)
        with ZipFile(archive) as bundle:
            if bundle.testzip() or any(bundle.read(path) != data for path, data in entries.items()):
                raise ValueError(f"Archive verification failed for {client}")
        hashes[archive.name] = hashlib.sha256(archive.read_bytes()).hexdigest()
    record = {"version": version, "sourceCommit": commit, "sha256": hashes}
    (directory / "release.json").write_text(json.dumps(record, indent=2) + "\n")
    print(directory)
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
