---
title: "Week 7 · S3 bucket policy for CloudFront"
weight: 7
chapter: false
pre: "<b>1.7.</b> "
description: "2–6 Nov 2026"
searchTerms: "s3 bucket policy sourcearn origin access control"
linkTitle: "Week 7"
---

2–6 Nov 2026

## work and results

| Activity or date | What I reviewed or did | Outcome |
| --- | --- | --- |
| Principal | I looked up the service identity `cloudfront.amazonaws.com` in the sample bucket policy. | I could explain which service sends the authenticated origin request. |
| Permission | I checked `s3:GetObject` and the bucket's object ARN. | The policy grants object reads. |
| Condition | I read the `AWS:SourceArn` condition and compared it with the distribution in the template. | I wrote down a pair of AWS tests using CloudFront and the S3 object URL. |

## takeaway

The template can be reviewed before AWS access is available.

## evidence

{{< media src="images/worklog/tuan_7_s3_bucket_policy.png" alt="The S3 policy scoped to CloudFront" caption="The S3 policy scoped to CloudFront" class="" >}}
