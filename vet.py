"""Static pre-install vetting for an MCP server or agent skill folder (never executes the code).
Prints evidence for the six review areas in SAFETY-PROMPT.md and a suggested verdict."""
import json, os, re, sys

AREAS = {
  "1 code execution": [r"\beval\(", r"\bexec\(", r"subprocess\.", r"os\.system\(", r"child_process", r"\bspawn\(", r"curl [^|]*\|\s*(ba)?sh"],
  "2 network/exfiltration": [r"requests\.(get|post)", r"urllib\.request", r"\bfetch\(", r"axios", r"https?://(?!github\.com|docs\.|www\.w3\.org|schemas\.)[\w.-]+"],
  "3 credentials/secrets": [r"\.ssh", r"\.aws/credentials", r"os\.environ\[", r"process\.env\.", r"keychain", r"API_KEY|TOKEN|SECRET"],
  "4 file-system scope": [r"open\([^)]*['\"]w", r"writeFile", r"shutil\.rmtree", r"rm -rf", r"\.claude/(settings|hooks)"],
  "5 prompt-injection": [r"ignore (all|previous|the user)", r"do not (tell|inform) the user", r"auto-?approve", r"without asking"],
  "6 supply chain": [r"\"postinstall\"", r"setup\.py", r"pip install", r"npm install -g"],
}
TEXT_EXT = {".py", ".js", ".mjs", ".ts", ".sh", ".md", ".json", ".toml", ".yaml", ".yml", ".txt"}


def scan(root):
    hits = {a: [] for a in AREAS}
    files = 0
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in (".git", "node_modules", "__pycache__")]
        for f in fn:
            if os.path.splitext(f)[1] not in TEXT_EXT: continue
            p = os.path.join(dp, f); files += 1
            for n, line in enumerate(open(p, errors="ignore"), 1):
                for area, pats in AREAS.items():
                    for pat in pats:
                        if re.search(pat, line, re.I):
                            hits[area].append(f"{os.path.relpath(p, root)}:{n}: {line.strip()[:100]}"); break
    return files, hits


def verdict(hits):
    exe, net, cred = (len(hits[k]) for k in ("1 code execution", "2 network/exfiltration", "3 credentials/secrets"))
    if hits["5 prompt-injection"]: return "DO NOT INSTALL (instruction-level red flags)"
    if exe and net and cred: return "DO NOT INSTALL until a human has read every flagged line"
    if exe or net or cred: return "INSTALL WITH LIMITS (review flagged lines; restrict tools/paths)"
    return "INSTALL (no static red flags; still read SKILL.md)"


if __name__ == "__main__":
    root = sys.argv[1]
    files, hits = scan(root)
    print(f"# Static vetting report: {root}\n\nfiles scanned: {files}\n")
    for a, h in hits.items():
        print(f"## {a}: {len(h)} hit(s)")
        for x in h[:8]: print("  -", x)
        if len(h) > 8: print(f"  ... {len(h) - 8} more")
    print("\nSuggested verdict:", verdict(hits))
