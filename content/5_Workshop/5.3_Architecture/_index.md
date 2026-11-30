---
title: "Architecture"
weight: 3
chapter: false
pre: "<b>5.3.</b> "
description: "Viewer HTTPS, OAC signing and the bucket policy."
searchTerms: "architecture diagram drawio OAC cloudfront cache private s3"
---

{{< media src="images/architecture_en.png" alt="Browser sends HTTPS to CloudFront. OAC signs origin requests to the private Amazon S3 bucket." caption="HTTPS for visitors and signed requests to the private origin" class="" >}}

{{< asset_link src="lab_frontend_static/kien_truc_s3_cloudfront.drawio" text="Download the editable architecture (draw.io)" download="yes" >}}

## request flow

1. The viewer requests `/` over HTTPS. CloudFront uses `index.html` as the default root object.
2. If the object has to be fetched from the origin, CloudFront signs the origin request with OAC and sends it to the bucket's regional S3 REST endpoint.
3. S3 applies the bucket policy. Object reads are allowed for the CloudFront service principal when `AWS:SourceArn` identifies the lab distribution.
4. The browser requests `assets/style.css` separately through the same distribution. S3 Block Public Access is enabled on the bucket.

| Setting | Value in the lab |
| --- | --- |
| Origin | S3 regional REST endpoint |
| OAC | S3 · always sign · SigV4 |
| Viewer protocol | Redirect HTTP to HTTPS |
| Default root object | `index.html` |
| S3 access | Bucket owner enforced · all four public access blocks on |

[AWS · Restrict access to an Amazon S3 origin](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html) · [AWS · Default root object](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DefaultRootObject.html) · [AWS architecture icons](https://aws.amazon.com/architecture/icons/)
