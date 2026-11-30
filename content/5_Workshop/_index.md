---
title: "Workshop"
weight: 5
chapter: false
pre: "<b>5.</b> "
description: "Architecture, deployment steps and AWS validation evidence."
searchTerms: "S3 CloudFront OAC AWS lab hosting CDN"
---

## image thumbnail generation on AWS

Create the stack in the AWS Console and test image processing in CloudShell. The guide includes the lab package and a list of screenshots to capture.


## delivering a static website with private Amazon S3 and CloudFront

On **29 November 2026**, I deployed the “Thư viện mẫu” HTML/CSS site on AWS. The CloudFormation stack and S3 bucket were in Sydney (`ap-southeast-2`). The homepage and stylesheet returned HTTP 200 through CloudFront, and the anonymous direct S3 object request returned HTTP 403.

{{< section_link ref="/5_Workshop/5.5_Validation" text="See the lab results and evidence" >}}

{{< pages >}}
