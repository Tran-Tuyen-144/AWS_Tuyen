---
title: "Architecture and data flow"
weight: 3
chapter: false
pre: "<b>5.3.</b> "
description: "React, integration boundaries, and the team's AWS services."
searchTerms: "Cloud Library React Vite frontend"
---

## team architecture

{{< media src="images/cloud_library_workshop/frontend_flow.svg?featherlight=false" alt="The React browser client uses Cognito. CloudFront serves frontend files from S3 and forwards API requests to API Gateway and Lambda, with DynamoDB and a content S3 bucket behind the backend." caption="High-level request flow based on the final branch." >}}

| Frontend flow | Component responsibility |
| --- | --- |
| Load the interface | CloudFront serves React/Vite files from a private S3 bucket. OAC allows CloudFront to read the origin. |
| Sign in and call the API | Amazon Cognito manages identity. The frontend passes session information to the API and displays sign-in, session expiry, or permission feedback. |
| Catalog, drafts, and loans | API Gateway and Lambda receive requests. The backend checks permissions, and DynamoDB stores application records. |
| Covers and documents | S3 stores files. For flows that require file access, the backend checks permissions and issues a signed URL. |
| Diagnose errors | The team uses CloudWatch to inspect backend errors. The frontend gives users feedback they can act on. |

Sample data supported early screen development. The merged frontend uses API adapters to receive shared data. Reader, author, and staff actions are subject to backend role checks.

- [API and session code](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/api/runtime.js) · [Team infrastructure template](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/infra/template.mjs)
