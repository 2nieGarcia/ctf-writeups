---
title: ARMssembly 2
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2021
difficulty: medium
points:
solved: upsolve
tags: [arm64, assembly, loops]
---

# ARMssembly 2

> func1 loops arg times and adds 3 each time, so it returns 3 * arg, wrapped to 32 bits.

## Challenge

An ARM64 assembly file, `chall_2.S`, and one argument. Answer as 8 hex digits.

## Solve

`func1` keeps two locals at 0: a counter and a sum. Each round it adds 3 to the sum and 1 to the counter. `cmp` and `bcc` repeat while the counter is lower than the argument.

So the result is `3 * arg`. The registers are 32 bits, so it wraps: `(3 * arg) & 0xffffffff`, then `format(..., '08x')`.

Flag: `REDACTED`

## Lessons

- For a loop, run 2 or 3 rounds by hand and find the pattern.
- CyberChef "To Hex" converts text, not numbers. I got a 20-character answer that way. Use "To Base" 16, or Python `'08x'`.
