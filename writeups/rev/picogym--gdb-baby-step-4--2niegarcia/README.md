---
title: GDB baby step 4
author: 2nieGarcia
date: 2026-12-13
event: picogym
difficulty: easy
points:
solved: upsolve
tags: [gdb, x86]
---

# GDB baby step 4

> main calls a function that multiplies by a constant. That constant is the answer.

## Challenge

A 64-bit ELF, `debugger0_d`. The flag is the constant that `eax` is multiplied by in the called function.

## Solve

`disassemble main` shows a `call` to another function. `disassemble func1` shows `imul eax, eax, 0x....`. The flag is that constant in decimal.

Flag: `REDACTED`

## Lessons

- Follow the `call`. The interesting part is often one function down.
