# How this entry was checked

## Compile

```bash
python3 -m py_compile main.py
```

Finishes silently, with no errors.

## Run twice, compare bytes

```bash
rm -rf /tmp/out-noodle-instant-pack-1 /tmp/out-noodle-instant-pack-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-noodle-instant-pack-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-noodle-instant-pack-2 python3 main.py
cmp /tmp/out-noodle-instant-pack-1/entry.txt /tmp/out-noodle-instant-pack-2/entry.txt
```

`cmp` stays quiet: the two outputs are byte-identical. `main.py`
writes a fixed string only — no clock, no random numbers, no
downloads — so the same source always yields the same text. After
writing, `main.py` reads the file back as bytes and compares
them with the entry encoded as UTF-8, failing loudly if the
bytes on disk differ.

## Gate

```bash
python3 -c "t=open('/tmp/out-noodle-instant-pack-1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
wc -c /tmp/out-noodle-instant-pack-1/entry.txt
```

The entry is one line, 152 characters (152 bytes), inside the
required 1–180 character range, with no trailing newline.
