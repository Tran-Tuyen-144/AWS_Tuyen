---
title: "Validation"
weight: 5
chapter: false
pre: "<b>5.5.</b> "
description: "Observed AWS HTTP results in Sydney, with screenshots."
searchTerms: "validation http 200 403 404 tests"
---

## AWS validation on 29 November 2026

I uploaded `index.html` and `assets/style.css` to the stack's S3 bucket in **Sydney (`ap-southeast-2`)**. I then opened the sample library website over HTTPS and ran three checks in CloudShell.

| check | observed result | observation |
| --- | --- | --- |
| Homepage through CloudFront | **HTTP 200** | The browser displayed the sample library page. |
| `/assets/style.css` through CloudFront | **HTTP 200** | The separate stylesheet request succeeded. |
| Anonymous direct S3 request for `index.html` | **HTTP 403** | S3 denied the direct request for the uploaded object. |

{{< media src="images/lab_evidence/website_cloudfront.png" alt="The sample library page with its CloudFront domain in the browser address bar" caption="The sample page opened through CloudFront." >}}

{{< media src="images/lab_evidence/kiem_thu_http_sydney.png" alt="CloudShell shows HTTP 200 for the homepage and CSS and HTTP 403 for direct S3 access" caption="Three HTTP checks in CloudShell on 29 November 2026." >}}

[CloudFront URL recorded during validation](https://d2vtteg8cfsxyu.cloudfront.net). The URL may become unavailable after cleanup.

## repeat the checks

In CloudShell, reuse the variables from deployment. The final request checks anonymous direct access to the uploaded file.


```bash
curl -sS -o /dev/null -w 'Homepage: %{http_code}\n' "$website/"
curl -sS -o /dev/null -w 'CSS: %{http_code}\n' "$website/assets/style.css"
curl -sS -o /dev/null -w 'Direct S3: %{http_code}\n' \
  "https://$bucket.s3.$region.amazonaws.com/index.html"
```


## local results before deployment

The homepage and CSS returned HTTP 200. The `/missing.css` path returned HTTP 404 in the local run.

{{< asset_link src="lab_frontend_static/ket_qua.txt" text="Read the local test output" >}} · {{< asset_link src="lab_frontend_static/ket_qua_cau_hinh.txt" text="Read the template check output" >}}
