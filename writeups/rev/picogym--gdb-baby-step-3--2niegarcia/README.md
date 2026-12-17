---
title: GDB baby step 3
author: 2nieGarcia
date: 2026-12-13
event: picogym
difficulty: easy
points:
solved: upsolve
tags: [gdb, x86, endianness]
---

# GDB baby step 3

> A 4-byte constant is stored on the stack. Read its bytes as they sit in memory.

## Challenge

A 64-bit ELF, `debugger0_c`. The flag is the 4 bytes of the constant as they appear in memory.

## Solve

`main` stores a constant with `mov DWORD PTR [rbp-0x4], <value>`.

1. Break on the line right after that store (a breakpoint stops before its line runs).
2. `x/4xb $rbp-4` shows the 4 bytes.

x86 is little-endian, so the bytes in memory are in the reverse order of the constant in the code.

Flag: `REDACTED`

## Lessons

- Read stack values while the function is still running. After `main` returns, that memory is garbage.
- Little-endian: smallest byte first.
