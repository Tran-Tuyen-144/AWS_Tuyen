---
title: "Clean up"
weight: 6
chapter: false
pre: "<b>5.6.</b> "
description: "Remove practice objects and delete the lab stack."
searchTerms: "cleanup delete stack s3 bucket"
---

## after an AWS test run

Use the values obtained from the lab stack. Verify that the bucket contains only the practice objects and that the stack name belongs to this lab. Remove the two sample objects before deleting the stack. CloudFormation can then remove the bucket, the distribution and OAC.


```bash
aws s3 rm "s3://$bucket/index.html" --region "$region"
aws s3 rm "s3://$bucket/assets/style.css" --region "$region"
aws cloudformation delete-stack --stack-name "$stack" --region "$region"
aws cloudformation wait stack-delete-complete --stack-name "$stack" --region "$region"
```


If deletion fails, check the CloudFormation events. An object still present in the bucket or a CloudFront distribution taking time to disable can affect deletion. A local-only run leaves its temporary directory automatically after the script exits.
