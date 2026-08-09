#!/usr/bin/env python3
"""
dev_pad.py — DevPad (SudarshanTechLabs)

Small dev multi-tool: JSON pretty/validate, Base64 enc/dec, JWT decode, UUID, hashes,
epoch↔date, regex test. Reads the argument, or stdin if omitted. Stdlib only.

Usage:
  python3 dev_pad.py json '{"a":1}'
  python3 dev_pad.py b64enc "hello"   |  b64dec "aGVsbG8="
  python3 dev_pad.py jwt <token>
  python3 dev_pad.py uuid
  python3 dev_pad.py hash "text"       # md5 / sha1 / sha256
  python3 dev_pad.py epoch 1700000000  |  epoch now
  python3 dev_pad.py regex "\\d+" "ab12cd34"
  python3 dev_pad.py --about
"""
import re
import sys
import json
import uuid
import base64
import hashlib
from datetime import datetime, timezone

ABOUT = ("\n  DevPad v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def arg_or_stdin(args):
    if args:
        return " ".join(args)
    return sys.stdin.read().strip() if not sys.stdin.isatty() else ""


def b64pad(s: str) -> str:
    return s + "=" * (-len(s) % 4)


def do(cmd, args):
    if cmd == "json":
        obj = json.loads(arg_or_stdin(args))
        return json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True)
    if cmd == "b64enc":
        return base64.b64encode(arg_or_stdin(args).encode()).decode()
    if cmd == "b64dec":
        return base64.b64decode(b64pad(arg_or_stdin(args))).decode(errors="replace")
    if cmd == "jwt":
        tok = arg_or_stdin(args).strip()
        parts = tok.split(".")
        if len(parts) < 2:
            return "Not a JWT (need header.payload.signature)"
        header = json.loads(base64.urlsafe_b64decode(b64pad(parts[0])))
        payload = json.loads(base64.urlsafe_b64decode(b64pad(parts[1])))
        out = ["HEADER:", json.dumps(header, indent=2), "PAYLOAD:", json.dumps(payload, indent=2)]
        if "exp" in payload:
            exp = datetime.fromtimestamp(payload["exp"], timezone.utc)
            out.append(f"exp: {exp.isoformat()}  ({'EXPIRED' if exp < datetime.now(timezone.utc) else 'valid'})")
        return "\n".join(out)
    if cmd == "uuid":
        return str(uuid.uuid4())
    if cmd == "hash":
        data = arg_or_stdin(args).encode()
        return "\n".join(f"{n:<7} {hashlib.new(n, data).hexdigest()}"
                         for n in ("md5", "sha1", "sha256"))
    if cmd == "epoch":
        v = arg_or_stdin(args).strip()
        if v in ("", "now"):
            now = datetime.now(timezone.utc)
            return f"{int(now.timestamp())}  {now.isoformat()}"
        ts = int(v)
        return datetime.fromtimestamp(ts, timezone.utc).isoformat()
    if cmd == "regex":
        if len(args) < 2:
            return "usage: regex <pattern> <text>"
        pat, text = args[0], " ".join(args[1:])
        matches = re.findall(pat, text)
        return f"{len(matches)} match(es): {matches}" if matches else "no matches"
    return f"unknown command: {cmd}"


def main():
    if len(sys.argv) < 2 or sys.argv[1] == "--about":
        print(ABOUT if (len(sys.argv) > 1) else __doc__)
        return
    try:
        print(do(sys.argv[1], sys.argv[2:]))
    except Exception as e:
        print(f"error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
