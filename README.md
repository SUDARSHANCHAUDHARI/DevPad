# DevPad

Small dev multi-tool. Reads the argument, or stdin if omitted. Stdlib only.

```bash
python3 dev_pad.py json '{"a":1}'      # pretty + validate
python3 dev_pad.py b64enc "hi" | b64dec "aGk="
python3 dev_pad.py jwt <token>          # decode header/payload + expiry
python3 dev_pad.py uuid
python3 dev_pad.py hash "text"          # md5/sha1/sha256
python3 dev_pad.py epoch 1700000000 | epoch now
python3 dev_pad.py regex "\d+" "ab12"
```
