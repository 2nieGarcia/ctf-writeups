---
title: ARMssembly 0
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2021
difficulty: medium
points:
solved: upsolve
tags: [arm64, assembly]
---

# ARMssembly 0

> func1 compares the two arguments and returns the bigger one.

## Challenge

An ARM64 assembly file, `chall.S`, and a question: what does it print with two given arguments? Answer as 8 hex digits.

## Solve

There is no binary, so I read the source by hand.

- `main` runs `atoi` on argument 1 and argument 2, then calls `func1(arg1, arg2)`. The argument values come from the question text.
- `func1` does `cmp w1, w0` and `bls`: if arg1 is lower or the same, it returns arg2, otherwise arg1. So it returns the bigger one (unsigned).

Answer: `format(bigger, '08x')`.

Flag: `REDACTED`

## Lessons

- In ARM64 the destination is the first register, except `str`, which copies left to right.
- Arguments go in `w0`, `w1`, and the return value comes back in `w0`.
