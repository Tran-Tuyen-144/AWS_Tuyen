---
title: "Prerequisites"
weight: 2
chapter: false
pre: "<b>5.2.</b> "
description: "Python for local checks and AWS CLI for deployment."
searchTerms: "requirements powershell python scripts"
---

## local practice

Use Python 3, a browser and PowerShell. From the extracted workshop source, go to the lab directory and run the two checks.

```powershell
Set-Location .\static\lab_frontend_static
py -3 verify_lab.py
py -3 check_hosting.py
```

The first command creates and restores a temporary ZIP, then starts a loopback server for the three HTTP requests. The second reads the JSON template and checks the settings used in this lab. You can use `python` in place of `py -3` if that is the command available on your computer.

- {{< asset_link src="lab_frontend_static/verify_lab.py" text="Local package and HTTP test" download="yes" >}}
- {{< asset_link src="lab_frontend_static/check_hosting.py" text="Template configuration check" download="yes" >}}
- {{< asset_link src="lab_frontend_static/hosting_template.json" text="CloudFormation template" download="yes" >}}

## AWS deployment with CloudShell

Open AWS CloudShell in an account authorized to manage CloudFormation, S3 and CloudFront. The recorded run used Sydney (`ap-southeast-2`) for the CloudFormation stack and S3 bucket. CloudFront is global. For a new run, confirm which Region the lab account permits.
