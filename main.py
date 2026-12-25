#!/usr/bin/env python3
"""Write the one-line Wi-Fi router excuse entry to entry.txt.

The router frames dropping the call as rescue: it heard 'quick sync'
and chose violence. Short, deadpan, punchline last.
"""
import os, sys
ENTRY = "My router drops calls to save me from meetings—it heard 'quick sync' and chose violence."
def main():
    if not (1 <= len(ENTRY) <= 160) or "\n" in ENTRY:
        print("ERROR: entry must be one line, 1-160 chars", file=sys.stderr); return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else os.path.join(os.getcwd(), "output"))
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, "entry.txt")
    data = (ENTRY + "\n").encode("utf-8")
    with open(p, "wb") as f: f.write(data)
    with open(p, "rb") as f:
        if f.read() != data:
            print("ERROR: verification failed", file=sys.stderr); return 1
    print(f"Wrote {p} ({len(ENTRY)} chars + newline)")
    return 0
if __name__ == "__main__":
    sys.exit(main())
