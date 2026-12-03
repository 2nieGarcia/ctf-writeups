---
title: dryrun crackme
author: example
date: 2026-12-03
event: dryrun
difficulty: easy
points: 100
solved: yes
tags: [xor, ghidra, stripped]
---

# dryrun crackme

> Each input byte is XORed with 0x37, then the byte's position is added; the result is compared to a table. Reverse it: subtract the position, then XOR.

## Challenge

A single binary, `crackme`, which asks for a password.

## Triage

- `file`: ELF 64-bit, PIE, **stripped**, so there are no function names.
- `strings`: shows `Correct!` and `Wrong`, but no flag.

## Analysis

Stripped, so open **Window → Defined Strings** in Ghidra, double-click `Correct!`, and follow its reference to the check function (`FUN_00101209`).

The decompiler shows the check:

```c
for (i = 0; i < 0x22; i++)
    if ((byte)((input[i] ^ 0x37) + i) != DAT_00102020[i]) return 0;
```

`DAT_00102020` is a 34-byte table. Each input byte is XORed with `0x37`, then its index is added, and the result must match the table.

## Solve

Undo the steps in reverse order: subtract `i`, then XOR with `0x37`. Full script: [solve.py](solve.py).

```python
data = open('crackme', 'rb').read()
enc = data[0x2020:0x2020 + 0x22]           # table offset from Ghidra
print(''.join(chr(((b - i) & 0xff) ^ 0x37) for i, b in enumerate(enc)))
```

Flag: `DRYRUN{REDACTED}`

## Lessons

- Stripped binary: start from strings and follow their references (XREFs).
- Undo the operations in reverse order. XOR undoes XOR, and `-` undoes `+`.
- Read raw bytes straight from the file instead of copying them by hand.

## References

- Ghidra: Window → Defined Strings, and XREFs
