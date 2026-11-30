---
title: "Week 8 · Planning the local release checks"
weight: 8
chapter: false
pre: "<b>1.8.</b> "
description: "9–13 Nov 2026"
searchTerms: "local HTTP 200 404 css package"
linkTitle: "Week 8"
---

9–13 Nov 2026

## work and results

| Activity or date | What I reviewed or did | Outcome |
| --- | --- | --- |
| Archive | I listed the files that should exist after extraction. | I expected `index.html` at the root and `assets/style.css` under it. |
| HTTP | I selected `/`, `/assets/style.css` and `/missing.css`. | I assigned expected responses of 200, 200 and 404. |
| Repeatability | I put the file checks and requests in one sequence. | The same sequence can be repeated for the packaged lab. |

## takeaway

Checking CSS separately catches a broken path even when the homepage opens.

## evidence

{{< media src="images/worklog/tuan_8_ba_phep_thu_http.png" alt="Three HTTP cases in the local checklist" caption="Three HTTP cases in the local checklist" class="" >}}
