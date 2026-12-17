---
title: ARMssembly 1
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2021
difficulty: medium
points:
solved: upsolve
tags: [arm64, assembly]
---

# ARMssembly 1

> func does (a << b) / c - input, and main prints win when that is 0. So input = (a << b) / c.

## Challenge

An ARM64 assembly file, `chall_1.S`: for what argument does it print `win`, with three given variables? Answer as 8 hex digits.

## Solve

`func` puts the three variables and my input on the stack, then:

1. `lsl` shifts the first variable left by the second (`<<`)
2. `sdiv` divides that by the third
3. `sub` subtracts my input

`main` prints `You win!` when `func` returns 0 (`cmp w0, 0`, `bne`), so the input has to equal the result of steps 1 and 2.

Flag: `REDACTED`

## Lessons

- Name each stack slot (`[sp, 16]` = first variable) and track it like a variable.
