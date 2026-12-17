---
title: GDB baby step 1
author: 2nieGarcia
date: 2026-12-13
event: picogym
difficulty: easy
points:
solved: upsolve
tags: [gdb, x86, registers]
---

# GDB baby step 1

> The answer is the value in eax at the end of main.

## Challenge

A 64-bit ELF, `debugger0_a`. The flag is the value in `eax` at the end of `main`, in decimal.

## Solve

`disassemble main` shows a `mov eax, <constant>` right before `ret`. `eax` holds a function's return value on x86.

Break on the `ret` (`break *main+N`), `run`, then `info registers eax`. Convert to decimal.

Flag: `REDACTED`

## Lessons

- `eax` (or `rax`) is the return value.
