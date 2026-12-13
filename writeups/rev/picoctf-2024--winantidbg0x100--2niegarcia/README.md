---
title: WinAntiDbg0x100
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2024
difficulty: medium
points:
solved: upsolve
tags: [windows, anti-debug, ida, debugging]
---

# WinAntiDbg0x100

> The program only decodes the flag when IsDebuggerPresent returns 0. Run it under a debugger and set eax to 0 after the call.

## Challenge

A 32-bit Windows exe and `config.bin` (zip password `picoctf`). It must run under a debugger, and prints to the debug output.

## Solve

In IDA (Shift+F12), the string `Good job! Here's your flag` leads to the main logic. It calls `IsDebuggerPresent()`, and only decodes and prints the flag if the result is 0.

I used IDA's own debugger instead of x32dbg:

1. In the assembly, F2 on the `test eax, eax` right after `call ds:IsDebuggerPresent`.
2. Debugger, Select debugger, Local Windows debugger, then F9.
3. At the breakpoint, `EAX` is 1. Set it to 0 in the registers window.
4. F9 again. The flag is printed in IDA's Output window, through `OutputDebugStringW`.

Only change `EAX`. The program warns that the flag breaks if anything else is changed.

Flag: `REDACTED`

## Lessons

- IDA can debug Windows exes locally, so a second debugger isn't needed.
- For anti-debug challenges, patching the check is the solution. For crackmes it isn't.
