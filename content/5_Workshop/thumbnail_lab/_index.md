---
title: "Image thumbnail generation on AWS"
description: "Deploy the lab and collect evidence in the AWS Console."
weight: 8
hidden: true
disableNextPrev: true
outputs: ["HTML"]
---

## 1. overview

API Gateway receives a JPEG or PNG. Lambda produces a proportional JPEG with a maximum edge of 320 px, stores both images in private S3, and returns the thumbnail. CloudWatch records processing logs and tracks Lambda errors. The lab exercises this flow from CloudShell.

{{< section_link ref="/2_Proposal" text="See the proposal, architecture, and estimate" >}}

## 2. prerequisites

- Sign in to AWS Management Console, select **US East (N. Virginia) · us-east-1**, and open **CloudShell**.
- Use a lab account with permissions for CloudFormation, S3, Lambda, API Gateway, IAM, and CloudWatch. If AWS reports `AccessDenied`, inspect the permission for that operation before retrying.
- Download the template, handler, and three test files below. Keep track of the buckets and stack created for cleanup.

{{< asset_link src="lab_thumbnail/aws_thumbnail_lab.zip" text="Download aws_thumbnail_lab.zip" download="yes" >}}

## 3. prepare the package in CloudShell

In **CloudShell → Actions → Upload file**, upload `aws_thumbnail_lab.zip`. Run in **CloudShell**:

```bash
lab_dir=$(mktemp -d "$HOME/thumbnail-lab.XXXXXX")
unzip "$HOME/aws_thumbnail_lab.zip" -d "$lab_dir"
cd "$lab_dir"
bash prepare_console.sh
```

The script packages Pillow and the Lambda handler, then uploads the package and template to a private S3 bucket. Keep the CloudShell tab and the printed **Stack name**, **Template S3 URL**, **ArtifactBucket**, and **ArtifactKey**.

## 4. create the stack in the AWS Console

1. Open **CloudFormation** in `us-east-1`. Select **Create stack → With new resources (standard)**.
2. Select **Choose an existing template → Amazon S3 URL**. Paste the printed **Template S3 URL** and choose **Next**.
3. Enter the printed **Stack name**, **ArtifactBucket**, and **ArtifactKey**. Keep **BrowserOrigin** set to `http://localhost:8000`.
4. Under **Configure stack options**, acknowledge that CloudFormation may create IAM resources. Choose **Next → Submit**.
5. Wait for `CREATE_COMPLETE`. Check the API, Lambda function, image bucket, log group, and alarm under **Resources**. Open **Outputs** to see **Endpoint**, **ImageBucket**, **LogGroup**, and **Alarm**.

If stack creation fails, open **Events** and inspect the **Status reason** for the first resource marked `CREATE_FAILED`.

## 5. test and capture evidence

Return to the same directory in CloudShell and run:

```bash
bash verify_console.sh
```

| Test file | Expected result |
| --- | --- |
| `landscape.jpg` | HTTP 200, 320 × 180 px JPEG. |
| `portrait.jpg` | HTTP 200, 180 × 320 px JPEG. |
| `invalid.txt` | HTTP 415 and an `unsupported_type` response. |

The script saves responses and HTTP headers under `results/`. For the valid inputs, it uses `x-image-id` to verify both objects in S3. Use **CloudShell → Actions → Download file** with the full path printed by the script to download a result such as `landscape.jpg`.

| Capture | Where to look | What it should show |
| --- | --- | --- |
| 01 · Stack | **CloudFormation → Stacks → lab stack → Resources** | `CREATE_COMPLETE` and the lab resources. |
| 02 · Tests | **CloudShell**, after running `verify_console.sh` | Status codes 200, 200, and 415, image dimensions, and object checks. |
| 03 · Storage | **S3 → bucket from ImageBucket → Objects** | The `originals/` and `thumbnails/` prefixes. Check the same image ID in both if needed. |
| 04 · Logs | **CloudWatch → Logs → Log groups → group from LogGroup → most recent stream** | A `processed` line with the image ID and dimensions, and a `rejected` line for the text file. |
| 05 · Monitoring | **CloudWatch → Alarms → All alarms → alarm from the Alarm output** | The Lambda `Errors` metric and current alarm state. A handled HTTP 415 does not count as a Lambda invocation error. |
| 06 · Output | Open the JPEG downloaded from CloudShell | The output image with dimensions, or paired with capture 02 for verification. |

Evidence should reflect the actual results from the AWS account used for the lab.

## 6. clean up after capturing evidence

1. In **S3**, open the **ImageBucket** specified by the stack and choose **Empty** to remove the test objects. Check the bucket name before confirming.
2. In **CloudFormation**, delete the lab stack. Wait for deletion before returning to S3.
3. In **S3**, empty and delete the separate **ArtifactBucket** created in step 3. It holds this lab's Lambda package and template. Check the name in CloudShell's `lab.env` if needed.

## references

- [AWS CloudShell](https://docs.aws.amazon.com/cloudshell/latest/userguide/getting-started.html)
- [Create a stack from the CloudFormation console](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-create-stack.html)
- [View Lambda logs in CloudWatch](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-view.html)
