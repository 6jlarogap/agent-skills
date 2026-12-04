#!/usr/bin/env python3
"""Install the bundled skills and Codex session instructions."""

import os
import shutil
import stat
import sys
import tempfile
from pathlib import Path


SOURCE = Path(__file__).resolve().parent / "skills"
SKILLS = ("agents", "handover", "moah", "triz", "minto-pyramid")
BEGIN = b"<!-- BEGIN agent-skills session instructions -->"
END = b"<!-- END agent-skills session instructions -->"


def instruction_body(name):
    return (SOURCE / name / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[2].strip()


def instruction_block(skill_root):
    transfer = skill_root / "agents" / "references" / "session-transfer.md"
    agents = instruction_body("agents").replace(
        "(references/session-transfer.md)", f"(<{transfer.as_posix()}>)"
    )
    moah = skill_root / "moah" / "SKILL.md"
    handover = instruction_body("handover").replace(
        "(../moah/SKILL.md)", f"(<{moah.as_posix()}>)"
    )
    startup = (
        "Use both the `agents` and `handover` skills at the start of every new or resumed "
        "session. Read their installed `SKILL.md` files before proceeding. Follow the phase "
        "triggers below throughout the session.\n\n"
        f"- [agents](<{skill_root / 'agents' / 'SKILL.md'}>)\n"
        f"- [handover](<{skill_root / 'handover' / 'SKILL.md'}>)"
    )
    return b"\n".join((BEGIN, f"\n{startup}\n\n{agents}\n\n{handover}\n".encode(), END, b""))


def merge_instructions(original, block):
    lines = original.splitlines(keepends=True)
    starts = [index for index, line in enumerate(lines) if line.rstrip(b"\r\n") == BEGIN]
    ends = [index for index, line in enumerate(lines) if line.rstrip(b"\r\n") == END]
    if not starts and not ends:
        separator = b""
        if original and not original.endswith(b"\n\n"):
            separator = b"\n" if original.endswith(b"\n") else b"\n\n"
        return original + separator + block
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise ValueError("Global instructions contain malformed or duplicate agent-skills markers")
    return b"".join(lines[:starts[0]]) + block + b"".join(lines[ends[0] + 1:])


def read_instructions(path):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"Expected a regular instruction file at {path}")
    return path.read_bytes() if path.exists() else b""


def skill_files(root):
    files = {}
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink in skill directory at {path}")
        if path.is_file():
            files[relative] = path.read_bytes()
        elif path.is_dir():
            files[relative] = None
        else:
            raise ValueError(f"Unexpected entry in skill directory at {path}")
    return files


def write_instructions(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as staged:
        draft = Path(staged) / path.name
        draft.write_bytes(content)
        if path.exists():
            draft.chmod(stat.S_IMODE(path.stat().st_mode))
        else:
            draft.chmod(0o600)
        draft.replace(path)


def install():
    skill_root = Path.home() / ".agents" / "skills"
    settings = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser().resolve()
    instructions = settings / "AGENTS.override.md"
    original = read_instructions(instructions)
    if not original.strip():
        instructions = settings / "AGENTS.md"
        original = read_instructions(instructions)
    updated = merge_instructions(original, instruction_block(skill_root))

    missing = []
    for name in SKILLS:
        source, target = SOURCE / name, skill_root / name
        if target.is_symlink() or (target.exists() and (
            not target.is_dir() or skill_files(source) != skill_files(target)
        )):
            raise ValueError(f"Skill destination differs from this release: {target}")
        if not target.exists():
            missing.append((source, target))

    skill_root.mkdir(parents=True, exist_ok=True)
    for source, target in missing:
        with tempfile.TemporaryDirectory(dir=skill_root) as staged:
            draft = Path(staged) / source.name
            shutil.copytree(source, draft)
            draft.rename(target)
    if original != updated:
        write_instructions(instructions, updated)
    print(f"Skills installed in {skill_root}\nSession instructions installed in {instructions}")


if __name__ == "__main__":
    try:
        install()
    except (OSError, ValueError) as error:
        sys.exit(f"Installation failed: {error}")
