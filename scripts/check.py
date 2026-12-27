import pathlib
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
failed = []


def report(name, ok):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
    if not ok:
        failed.append(name)


required = [
    ".github/agents/build-engineer.agent.md",
    ".github/skills/project-scaffold/SKILL.md",
    ".github/skills/build-and-test/SKILL.md",
    ".github/skills/github-actions/SKILL.md",
    ".github/workflows/ci.yml",
    "src/hello.py",
    "tests/test_hello.py",
    "requirements.txt",
    "ci.sh",
    "ci.bat",
    ".gitignore",
    "README.md",
    "docs/architecture.md",
    "docs/usage.md",
    "docs/ai-log.md",
]
required += [
    f".github/prompts/{n}.prompt.md"
    for n in ["git-init", "create-project", "create-build", "create-actions", "check", "init"]
]
for path in required:
    report(f"file {path}", (ROOT / path).is_file())

try:
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    data = yaml.safe_load(text)
    systems = data["jobs"]["build"]["strategy"]["matrix"]["os"]
    report("workflow matrix", set(systems) == {"ubuntu-latest", "windows-latest", "macos-15-intel"})
    report("workflow scripts", "ci.sh" in text and "ci.bat" in text)
except Exception as error:
    report(f"workflow yaml: {error}", False)

tests = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"], cwd=ROOT)
report("unit tests", tests.returncode == 0)

exe = ROOT / "dist" / ("hello.exe" if sys.platform == "win32" else "hello")
report("executable", exe.is_file())

tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
bad = [p for p in tracked.stdout.splitlines() if p.startswith((".venv/", "build/", "dist/")) or p.endswith(".env")]
report("git has no build files or secrets", tracked.returncode == 0 and not bad)

print("RESULT:", "FAIL" if failed else "PASS")
sys.exit(1 if failed else 0)
