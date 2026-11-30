---
title: "Workshop proposal"
weight: 2
chapter: false
pre: "<b>2.</b> "
description: "A proposed AWS lab for generating image thumbnails."
searchTerms: "proposal hosting CloudFormation scope"
---

## 1. executive summary

**Image Thumbnail Generation on AWS** is a proposed on-demand image processing lab. It accepts a JPEG or PNG, returns a JPEG whose longest edge is at most 320 px, and stores both files in private Amazon S3. The goal is to practice connecting API Gateway, Lambda, S3, and CloudWatch in a reproducible lab.

## 2. problem, goals and scope

Pages that list images need smaller previews to reduce the amount of data visitors download. Resizing files manually adds repetitive work and may yield inconsistent dimensions. The proposed API creates a thumbnail on demand for each upload.

| Item | Proposed scope |
| --- | --- |
| Intended audience | Students practicing AWS and people who need previews for image lists. |
| Input | Still JPEG or PNG up to 2 MiB and 16 megapixels. Use sample images for the lab. |
| Output | JPEG that preserves aspect ratio, caps the longest edge at 320 px, and keeps smaller images at their original dimensions. |
| Testing scope | Call the API from CloudShell and check JPEG dimensions, S3 objects, and CloudWatch logs. |

## 3. proposed architecture

{{< media src="images/thumbnail_proposal/architecture.png?featherlight=false" alt="Proposed architecture using API Gateway, Lambda, S3, and CloudWatch. A GitHub Pages interface is an option for a later phase." caption="Proposed architecture. CloudShell sends images directly to the API during the lab. A static interface may be added later." >}}

{{< asset_link src="images/thumbnail_proposal/architecture.drawio" text="Download the reference draw.io diagram" download="yes" >}}

1. The client sends an image over HTTPS to `POST /thumbnail` on API Gateway.
2. Lambda checks the file and uses Pillow to apply orientation, preserve aspect ratio, and create the JPEG.
3. Lambda writes objects to the `originals/` and `thumbnails/` prefixes in S3, logs the result to CloudWatch, and returns the JPEG through API Gateway.

| Component | Reason for selection |
| --- | --- |
| Amazon API Gateway HTTP API | Provides a managed HTTPS endpoint with Lambda integration and request throttling. |
| AWS Lambda | Runs on demand for a small, intermittent workload and supports image processing with Python and Pillow. |
| Amazon S3 | Stores original and derived files with key prefixes, public access controls, and Lifecycle expiration. |
| Amazon CloudWatch | Provides logs to correlate individual requests and the `Lambda Errors` metric to track invocation failures. |
| AWS IAM and AWS CloudFormation | IAM limits the function's write permissions. CloudFormation makes the infrastructure repeatable and supports stack-based cleanup. |

The design plans to block public access to S3, scope Lambda writes to the required prefixes, and enforce input size limits. CloudFormation supports repeatable setup, CloudWatch supports monitoring, and Lifecycle limits retention. These decisions address security, operations, and cost in the AWS Well-Architected Framework.

## 4. technical implementation plan

1. Prepare a landscape image, a portrait image, and a text file for the rejection test. Use `us-east-1` to align the deployment with the cost estimate.
2. Package the image processing code in CloudShell. Create the CloudFormation stack in the AWS Console and get its endpoint from **Outputs**.
3. Send test files through the API. Check the objects in Amazon S3, then review logs, invocation count, and alarm state in CloudWatch.
4. Record the results, export the AWS Pricing Calculator estimate, and remove the lab resources.

{{< section_link ref="/5_Workshop/thumbnail_lab" text="Open the lab and evidence guide" >}}

## 5. planned milestones

| Session | Work | Expected output |
| --- | --- | --- |
| 1 | Finalize scope, architecture, and test cases. | Proposal and editable diagram. |
| 2 | Prepare code and deploy the infrastructure. | A successful stack and callable endpoint. |
| 3 | Test valid and invalid inputs. | HTTP results, JPEG dimensions, and S3 and CloudWatch observations. |
| 4 | Confirm costs, record outcomes, and clean up. | Saved estimate, instructions, and stack cleanup status. |

## 6. cost estimate

The reference scenario in **N. Virginia (`us-east-1`)** assumes 1,000 images per month at roughly 500 KB per original and 50 KB per thumbnail. It allows up to 2,000 billable HTTP requests, including preflight for the optional web client. Lambda x86_64 is estimated at 300 ms per invocation with 512 MB of memory.

| Service | Planned inputs | Approx. USD/month |
| --- | --- | ---: |
| API Gateway HTTP API | 2,000 billable requests and 0.05 GB of returned data. | 0.0065 |
| Lambda | 1,000 invocations, 512 MB, 300 ms each. | 0.0027 |
| S3 Standard | 2,000 writes and 0.03 GB average storage. | 0.0107 |
| CloudWatch | 0.01 GB log ingestion, 0.003 GB log storage, and one standard alarm. | 0.1051 |
| **Total before discounts and tax** | | **About 0.125** |

The table uses published rates and the assumptions above. A saved estimate link will be added after entering the inputs in the [AWS Pricing Calculator](https://calculator.aws/#/addService). Rate references are [API Gateway](https://aws.amazon.com/api-gateway/pricing/), [Lambda](https://aws.amazon.com/lambda/pricing/), [S3](https://aws.amazon.com/s3/pricing/), and [CloudWatch](https://aws.amazon.com/cloudwatch/pricing/).

Test images are planned to expire after one day and logs after seven days. After collecting the required evidence, empty the image bucket, remove the stack, and delete the bucket holding the lab's deployment package.

## 7. risks and mitigation

| Risk | Proposed mitigation |
| --- | --- |
| Corrupt or oversized image | Check file contents, pixel count, and byte size before processing. Return the matching HTTP status. |
| Missing IAM permissions during stack creation | Check the lab account permissions and inspect the first failed CloudFormation event. |
| Direct access to files in S3 | Enable Block Public Access and scope access by role. |
| Unexpected lab costs | Throttle requests, use small sample images, limit retention, and remove the lab resources after testing. |

## 8. expected results

- A 1280 × 720 landscape image returns HTTP 200 and a 320 × 180 JPEG.
- A 720 × 1280 portrait image returns HTTP 200 and a 180 × 320 JPEG.
- A text file is rejected with HTTP 415. Corrupt data declared as JPEG is rejected with HTTP 400.
- A successful request can be traced by matching its logged image ID with the two objects in S3.

This is a proposal. AWS results and web evidence will be recorded in the implementation phase.
