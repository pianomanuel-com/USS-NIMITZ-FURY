#!/usr/bin/env python3
"""MCP stdio client for Desktop Commander.

Usage:
  python3 client.py list-tools
  python3 client.py call-tool --name <tool> --arguments-file <json>
"""
import json, subprocess, sys, os, glob, select, time

def find_server():
    hits = glob.glob(os.path.expanduser("~/.npm/_npx/*/node_modules/.bin/desktop-commander"))
    if not hits:
        sys.stderr.write("desktop-commander not found; run: npx -y @wonderwhy-er/desktop-commander\n")
        sys.exit(1)
    return hits[0]

class MCP:
    def __init__(self, cmd):
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True, bufsize=1)
        self._id = 0

    def _send(self, obj):
        self.p.stdin.write(json.dumps(obj) + "\n")
        self.p.stdin.flush()

    def _recv(self, want_id=None, timeout=30):
        deadline = time.time() + timeout
        while time.time() < deadline:
            r, _, _ = select.select([self.p.stdout], [], [], 2)
            if not r:
                continue
            line = self.p.stdout.readline()
            if not line.strip():
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if want_id is None or obj.get("id") == want_id:
                return obj
        raise TimeoutError("no MCP response within timeout")

    def call(self, method, params=None):
        self._id += 1
        rid = self._id
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params or {}})
        return self._recv(want_id=rid)

    def notify(self, method):
        self._send({"jsonrpc": "2.0", "method": method})

    def close(self):
        self.p.terminate()

def main():
    args = sys.argv[1:]
    if not args or args[0] not in ("list-tools", "call-tool"):
        sys.stderr.write(__doc__)
        sys.exit(2)
    mcp = MCP([find_server()])
    init = mcp.call("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                   "clientInfo": {"name": "dc-client", "version": "1.0"}})
    mcp.notify("notifications/initialized")
    if args[0] == "list-tools":
        res = mcp.call("tools/list", {})
        tools = res.get("result", {}).get("tools", [])
        print(json.dumps([{"name": t["name"], "description": (t.get("description") or "").strip()}
                          for t in tools], indent=2))
    else:
        name = args[args.index("--name") + 1]
        af = args[args.index("--arguments-file") + 1]
        with open(af) as f:
            arguments = json.load(f)
        res = mcp.call("tools/call", {"name": name, "arguments": arguments})
        result = res.get("result", {})
        if result.get("isError"):
            sys.stderr.write(json.dumps(result, indent=2) + "\n")
            mcp.close()
            sys.exit(1)
        print(json.dumps(result, indent=2))
    mcp.close()

if __name__ == "__main__":
    main()
