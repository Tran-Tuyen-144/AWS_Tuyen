---
title: "Deploying the sample"
weight: 4
chapter: false
pre: "<b>5.4.</b> "
description: "Windows packaging and CloudShell deployment in Sydney."
searchTerms: "deploy cloudformation validate-template s3 sync"
---

## prepare the package for CloudShell

Open PowerShell in `static/lab_frontend_static/` and package the CloudFormation template and website directory. In CloudShell, choose **Actions → Upload file** and upload `fcaj_lab.zip`.


```powershell
Compress-Archive -Path .\hosting_template.json, .\site -DestinationPath .\fcaj_lab.zip -Force
```


{{< asset_link src="lab_frontend_static/hosting_template.json" text="Download hosting_template.json" download="yes" >}}

## create the stack in Sydney

Run the following commands in CloudShell. Keep the same session for the stack name, Region and output values. Wait for `CREATE_COMPLETE` before uploading the files.


```bash
lab_dir=$(mktemp -d "$HOME/fcaj-lab.XXXXXX")
unzip "$HOME/fcaj_lab.zip" -d "$lab_dir"
cd "$lab_dir"

region=ap-southeast-2
stack="fcaj-static-lab-$(date +%Y%m%d-%H%M%S)"
aws cloudformation deploy --template-file hosting_template.json \
  --stack-name "$stack" --region "$region"
```


## upload the website to S3


```bash
bucket=$(aws cloudformation describe-stacks \
  --stack-name "$stack" --region "$region" \
  --query "Stacks[0].Outputs[?OutputKey=='BucketName'].OutputValue | [0]" \
  --output text)

website=$(aws cloudformation describe-stacks \
  --stack-name "$stack" --region "$region" \
  --query "Stacks[0].Outputs[?OutputKey=='WebsiteUrl'].OutputValue | [0]" \
  --output text)

aws s3 sync ./site/ "s3://$bucket/" --region "$region"
echo "$website"
```


The sync command uploads `index.html` and `assets/style.css` to the bucket. Open the printed CloudFront URL to view the page.

## issues in the recorded deployment

- The first attempt targeted Singapore (`ap-southeast-1`). A service control policy denied `cloudformation:DescribeStacks`. I then checked the stack in Sydney (`ap-southeast-2`), received a response indicating that it did not exist there, and successfully created it in that Region.
- While waiting, I pressed Ctrl+C in CloudShell. I checked the existing stack in Sydney before uploading the files. The stack returned its S3 bucket name and CloudFront URL, and the three HTTP checks produced the expected results.

{{< section_link ref="/5_Workshop/5.5_Validation" text="See the AWS validation evidence" >}}
