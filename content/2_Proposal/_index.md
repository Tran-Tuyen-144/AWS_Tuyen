---
title: "Workshop proposal"
weight: 2
chapter: false
pre: "<b>2.</b> "
description: "A small static site behind CloudFront with a private S3 origin."
searchTerms: "proposal hosting CloudFormation scope"
---

## problem statement

A static website needs to load both the document and its assets on every release. This workshop shows how to inspect the deliverable locally and prepare a public HTTPS URL while keeping the files in a private S3 bucket.

## scope and deliverables

| Item | Deliverable |
| --- | --- |
| Sample website | One HTML page and one CSS file with a relative asset path |
| Local acceptance | Package and extract the site, then check the homepage, stylesheet and missing file over HTTP |
| Proposed AWS infrastructure | Private S3 REST origin, CloudFront distribution and Origin Access Control |
| Handover | Source files, CloudFormation template, editable architecture and a validation checklist |

## milestones

1. Inspect the sample website and identify each file the browser requests.
2. Run and record the local HTTP checks.
3. Review the architecture and confirm that the bucket policy is restricted to the distribution.
4. Deploy the sample when the AWS account and permissions are available. Record actual responses and remove the lab resources after testing.

## costs and acceptance

S3 requests and storage, CloudFront delivery and any associated usage determine the cost. The local run uses Python and static files. For the AWS run, the acceptance checks are a working HTTPS homepage, a separate successful CSS request, and denied anonymous access to an existing S3 object. On 29 November 2026, I ran these checks in Sydney and observed HTTP 200, 200 and 403 respectively. {{< section_link ref="/5_Workshop/5.5_Validation" text="See the validation evidence" >}}.

{{< section_link ref="/5_Workshop" text="Open the workshop and sample files" anchor="" >}}
