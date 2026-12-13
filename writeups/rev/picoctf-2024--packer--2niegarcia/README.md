---
title: packer
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2024
difficulty: medium
points:
solved: upsolve
tags: [upx, packing, hex]
---

# packer

> The binary is UPX-packed. Unpack it and the flag is a hex string in .rodata.

## Challenge

A 64-bit ELF, `out`. Searching for the error message in IDA finds nothing.

## Solve

`strings out | head` shows `UPX!`, so the binary is packed and IDA only sees the unpacker.

1. `upx -d out -o out_unpacked`
2. Open `out_unpacked` in IDA. Now the strings and `main` are readable.
3. In `.rodata` there is a long hex string starting with `7069636f`, which is `pico` in ASCII.
4. CyberChef From Hex turns it into the flag.

Flag: `REDACTED`

## Lessons

- Run `strings | head` before opening IDA. `UPX!` means unpack first.
- `7069636f` = `pico`. Remember it.
