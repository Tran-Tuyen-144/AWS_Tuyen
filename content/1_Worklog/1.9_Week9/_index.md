---
title: "Week 9 · Mapping the CloudFront and S3 request path"
weight: 9
chapter: false
pre: "<b>1.9.</b> "
description: "16–20 Nov 2026"
searchTerms: "cloudfront s3 diagram root object design"
linkTitle: "Week 9"
---

16–20 Nov 2026

## work and results

| Activity or date | What I reviewed or did | Outcome |
| --- | --- | --- |
| Viewer request | I mapped HTTPS from the browser to CloudFront. | I could identify the address the viewer opens. |
| Origin request | I added OAC on the CloudFront request to the S3 REST origin. | I documented where the request is signed and where the object permission is evaluated. |
| 20 Nov | I prepared the architecture description and listed `index.html` as the default root object. | The diagram supports the sequence of AWS validation steps. |

## takeaway

One diagram explains where the request goes and where access is controlled.

## evidence

{{< media src="images/worklog/tuan_9_cau_hinh_cloudfront.png" alt="Origin, HTTPS and default root settings" caption="Origin, HTTPS and default root settings" class="" >}}
