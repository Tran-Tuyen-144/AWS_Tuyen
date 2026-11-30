---
title: "Introduction"
weight: 1
chapter: false
pre: "<b>5.1.</b> "
description: "The local exercise and its AWS deployment."
searchTerms: "introduction sample html css"
---

This lab starts from two local files, an HTML document and its stylesheet. I checked the archive and served the extracted copy over HTTP. I then deployed the same files through CloudFront using a private S3 bucket as its origin.

## lab outputs

- An extractable site package with `index.html` and `assets/style.css`.
- A local test result showing 200 for the homepage and stylesheet and 404 for a missing path.
- A CloudFormation template defining a private S3 origin, a CloudFront distribution, OAC and a scoped read policy.
- AWS HTTPS and direct S3 access results with browser and CloudShell screenshots.

{{< asset_link src="lab_frontend_static/site/index.html" text="Open the HTML/CSS example" >}}
