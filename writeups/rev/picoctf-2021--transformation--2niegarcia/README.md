---
title: Transformation
author: 2nieGarcia
date: 2026-12-11
event: picoctf-2021
difficulty: easy
points:
solved: upsolve
tags: [python, encoding, unicode]
---

# Transformation

> Every two flag characters were packed into one 16-bit Unicode character. Split each one back into two bytes.

## Challenge

A file `enc` full of what looks like Chinese characters, and the encoding line:

```python
''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) for i in range(0, len(flag), 2)])
```

## Solve

The characters are not Chinese. Each one is two flag characters stuck together: the first one shifted left by 8 bits (times 256), plus the second one.

To undo it, for each character `c` in `enc`:

- first char: `ord(c) // 256`
- second char: `ord(c) % 256`

Same idea as splitting 4713 into 47 and 13 with `// 100` and `% 100`.

Flag: `REDACTED`

## Lessons

- Inverting is not flipping each operator. I first wrote `/ 8` and mixed up `chr` and `ord`. Work backwards from what the encoder did.
- A small decimal example made `// 256` and `% 256` click.
