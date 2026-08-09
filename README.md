<h1 align="center">DevPad</h1>

<p align="center">Small dev multi-tool</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Small dev multi-tool: JSON pretty/validate, Base64 enc/dec, JWT decode, UUID, hashes, epoch↔date, regex test. Reads the argument, or stdin if omitted. Stdlib only.

## Usage

```bash
python3 dev_pad.py json '{"a":1}'
python3 dev_pad.py b64enc "hello"   |  b64dec "aGVsbG8="
python3 dev_pad.py jwt <token>
python3 dev_pad.py uuid
python3 dev_pad.py hash "text"       # md5 / sha1 / sha256
python3 dev_pad.py epoch 1700000000  |  epoch now
python3 dev_pad.py regex "\d+" "ab12cd34"
python3 dev_pad.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## About

**DevPad** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
