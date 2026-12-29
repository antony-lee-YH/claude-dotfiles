import json, re, subprocess, sys

cmd = json.load(sys.stdin).get('tool_input', {}).get('command', '')
if 'git commit' in cmd:
    diff = subprocess.run(['git', 'diff', '--cached'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
    added = [l for l in diff.splitlines() if l.startswith('+')]
    pattern = re.compile(r'(AccountKey=|(KEY|SECRET|PASSWORD|TOKEN|CONNECTION_STRING)\w*\s*=\s*[\'"]?[A-Za-z0-9+/=_-]{20,})', re.I)
    if any(pattern.search(l) for l in added):
        print('Possible secret in staged changes. Remove it before committing.', file=sys.stderr)
        sys.exit(2)
