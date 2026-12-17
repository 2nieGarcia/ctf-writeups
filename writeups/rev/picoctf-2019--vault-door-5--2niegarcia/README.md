---
title: vault-door-5
author: 2nieGarcia
date: 2026-12-12
event: picoctf-2019
difficulty: easy
points:
solved: yes
tags: [java, base64, url-encoding]
---

# vault-door-5

> The input is URL-encoded, then Base64-encoded, then compared. Decode in reverse order.

## Challenge

A Java file, `VaultDoor5.java`.

## Solve

The check turns the password into `%xx` URL encoding, then Base64, and compares it to a fixed string.

Undo it backwards: Base64 decode the string, then URL decode the result (CyberChef: From Base64, then URL Decode).

Flag: `REDACTED`

## Lessons

- Last step first.
