---
title: Classic Crackme 0x100
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2024
difficulty: medium
points:
solved: upsolve
tags: [c, ida, brute-force, angr]
---

# Classic Crackme 0x100

> Each input letter is shifted forward by an amount that depends only on its position, three times. Brute force each position with the program's own math.

## Challenge

A 64-bit ELF that asks for a password and compares it, after a transform, to a fixed 50-letter string.

## Solve

In IDA (F5), `main` runs three rounds over the input. For each position `i` it computes a shift from `i` with `& 0x55`, `& 0x33`, `& 0xf` and some `>>`, then does:

```c
input[i] = (shift_part1 + input[i] - 'a' + shift_part2) % 26 + 'a';
```

After the three rounds it compares the input to the fixed string.

The shift depends only on the position, never on the letter, so each position can be solved alone. I copied the C lines into Python one to one, then for each position tried `a` to `z` and kept the letter that turned into the target letter. angr also finds it if the input is limited to `a` to `z`.

The password is then sent to the challenge server for the flag.

Flag: `REDACTED`

## Lessons

- Copy the decompiled lines character by character when porting. I "simplified" lines and added bugs.
- When the math is hard to invert, brute force one position at a time with the forward code.
