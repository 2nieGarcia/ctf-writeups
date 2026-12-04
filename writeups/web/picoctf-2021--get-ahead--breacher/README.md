---
title: GET aHEAD
author: breacher
date: 2026-12-04
event: picoctf-2021
difficulty: easy
points: 
solved: yes
tags: [web, http, http-methods, burp-suite]
---

# GET aHEAD

> The flag never shows up in the page body — the server only leaks it in a response header, and only when you ask with a `HEAD` request.

picoCTF 2021 (Web Exploitation, Easy) solved on the [CyLabs Academy](https://learn.cylabacademy.org) gym: "Find the flag being held on this server to get ahead of the competition".

![](1-challenge.png)

*Screenshots: [CyLabs Academy](https://learn.cylabacademy.org) — picoCTF 2021 gym, captured during my solve.*

## Solution

From the title itself, it had to do something with `HEAD`.

Clicking through the buttons just changes the page color from red to blue — that's all there is to the page, so I stopped looking at it and moved to the request instead:

![](2-devtools-network.png)

Using Burp Suite Repeater and changing the request method from either GET or POST to HEAD shows the flag immediately, in a custom `flag:` response header — somewhere a browser never shows you:

![](3-burp-post.png)

![](4-burp-head-flag.png)

## Result

Flag: `academy{r3j3ct_th3_du4l1ty_57462d9}`
