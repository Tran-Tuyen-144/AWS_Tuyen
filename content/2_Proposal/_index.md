---
title: "Proposal"
weight: 2
chapter: false
pre: "<b>2.</b> "
description: "Cloud Library Management System on AWS, including architecture, delivery plan, costs, and expected results."
searchTerms: "Cloud Library digital library React proposal architecture estimate"
---

## Cloud Library Management System

### 1. proposal summary

Cloud Library is a team project for the First Cloud AI Journey internship. It brings a digital collection and physical circulation into one website. Readers can find and read books and follow loan requests. Authors can manage drafts. Staff can carry out library and administrative tasks within their assigned roles.

My contribution focuses on the React/Vite frontend, including the catalog, reader and audio controls, loan notifications, drafts, and management filters. The team shares responsibility for APIs, data, and AWS operations. The Workshop documents the frontend work, local testing, and comparison with the integrated code.

[Read the proposed solution](#proposed-solution)

{{< section_link ref="/5_Workshop" text="Open the Cloud Library frontend workshop" >}}

### 2. problem and proposed solution {#2-problem-and-scope}

When book records, digital files, and circulation requests live in separate places, readers need several lookups to tell whether a title can be read online or borrowed. Staff also need a reliable way to match requests with available copies.

#### proposed solution {#proposed-solution}

The team proposes one Cloud Library catalog for both physical and digital books. From a title’s details page, readers can open digital material they have access to or request a physical copy. The account view shows request status and notifications so readers can see when a loan is pending, approved, or returned.

Authors submit manuscripts in a dedicated workspace. Administrators review submissions before publication, and librarians use the same system to process requests, check out copies, and record returns against available inventory.

The React/Vite frontend calls the API for role-specific data. Amazon Cognito verifies identity, the backend checks permissions and business states, DynamoDB stores records, and S3 holds book files. The architecture section below explains how these services connect.

#### scope by role

| Role | Scope |
| --- | --- |
| Reader | Search and filter books, read chapters or PDFs, save favorites, view history, and request a loan. |
| Author | Write drafts, attach digital content, and submit work for review. |
| Librarian | Process requests, check out or receive copies, and track their condition. |
| Administrator | Manage accounts, catalogs, and permissions, and review author and publication requests. |

The walkthrough should show that readers reach the correct book or loan, authors can track drafts, and staff can update the appropriate records.

### 3. solution architecture

{{< media src="images/cloud_library_proposal/system_architecture.png?featherlight=false" alt="Cloud Library architecture in AWS Singapore with CloudFront, Cognito, API Gateway, Lambda, S3, DynamoDB, CloudWatch, SES, and Gemini." caption="Group-supplied Cloud Library architecture diagram. Regional resources are in Singapore (ap-southeast-1)." class="proposal-evidence" >}}

{{< asset_link src="images/cloud_library_proposal/system_architecture.png" text="Open the full-size architecture diagram" >}}

| Component | Responsibility |
| --- | --- |
| React/Vite, CloudFront, and Amazon S3 | React runs in the browser. CloudFront serves the HTTPS build and uses OAC to read the private frontend bucket. |
| Amazon Cognito | Handles sign-in and identity verification. The API uses JWTs to authenticate requests. |
| Amazon API Gateway and AWS Lambda | Routes HTTP requests to the Node.js/Express service and handles application operations subject to permissions. |
| Amazon DynamoDB | Stores books, manuscripts, account records, loans, and their statuses. |
| Amazon S3 content bucket | Holds covers, PDFs, and content. The backend issues signed URLs when the user has access. |
| CloudFormation, IAM, and CloudWatch | Manages infrastructure as a stack, grants deployment permissions, and collects logs for diagnostics. |
| Secrets Manager and Google Gemini API | The server reads the Gemini key through Secrets Manager when the integration is enabled. |
| EventBridge Scheduler and Amazon SES | The reminder workflow uses a schedule and Lambda to send emails when the environment has the configuration and permissions. |

The build and content files use separate buckets and access policies. The API handles metadata and state. Access to files follows permissions, with business roles and state transitions checked in the backend.

### 4. technical implementation

1. Agree on workflows and test data for each role. Define which fields the frontend displays and which conditions the API enforces.
2. Build React/Vite screens with sample data. Test the catalog, navigation, empty and error states, and save feedback.
3. Connect the screens to the shared API. Check sessions, uploads, catalog data, and state transitions in a test environment.
4. Package and release the build. The team uses CloudFormation to manage resources and checks backend permissions and logs.
5. Record test cases, screenshots, and video evidence. Track features that still need acceptance.

### 5. delivery milestones

| Phase | Planned output |
| --- | --- |
| Scope and design | Role-based scope, data model, and deployment diagram. |
| Frontend development | Reader, borrowing, author, and staff screens that can be checked with sample data. |
| Team integration | Core screens that use shared data, authentication, file access, and error handling. |
| Validation and handover | Build, scenarios, demo, operations notes, and cost estimate. |

### 6. cost estimate

The supplied estimate models a demo workload. Most regional services in the estimate use Singapore. CloudFront follows the distribution traffic assumptions shown in the image.

| Service | Usage in the estimate | USD/month |
| --- | --- | ---: |
| Amazon CloudFront | 100,000 HTTPS requests and 10 GB of data transfer out | 1.32 |
| AWS Lambda | 100,000 requests and 30,000 GB-seconds on ARM | 0.42 |
| Amazon S3 | 10 GB-months stored, 1,000 Tier 1 requests, and 10,000 Tier 2 requests | 0.26 |
| Amazon API Gateway | 100,000 HTTP API requests | 0.13 |
| Amazon SES | 1,000 recipient deliveries | 0.10 |
| Amazon DynamoDB | 1 GB-month, 55,000 read units, and 11,000 write units | 0.02 |
| **Subtotal for six configured services** | | **2.25** |

{{< media src="images/cloud_library_proposal/aws_pricing_estimate.png?featherlight=false" alt="Cloud Library estimate showing 1.32 USD for CloudFront, 0.42 USD for Lambda, and a Configure state for Cognito." caption="Group-supplied estimate screenshot with the Account column redacted." class="proposal-evidence" >}}

{{< asset_link src="images/cloud_library_proposal/aws_pricing_estimate.png" text="Open the full-size cost estimate" >}}

Cognito still reads **Configure**. The USD 2.25 monthly subtotal covers six configured rows. It excludes Cognito, CloudWatch, Secrets Manager, and Gemini. Monitor CloudFront transfer, S3 retention, and API volume to revise the estimate when the workload changes.

### 7. risks and mitigations

| Risk | Planned mitigation |
| --- | --- |
| Incorrect permissions | Enforce roles in the API, review IAM for each environment, and keep buckets private. |
| Stale application state | Show save feedback, refresh the record, and test network failures, expired sessions, and repeated actions. |
| Invalid files or expired links | Check formats and sizes, verify storage keys, and issue time-limited signed URLs. |
| Optional services unavailable | Record Gemini and reminder status separately and verify configuration and permissions in the active environment. |
| Cost growth | Review workload assumptions, monitor traffic, set budget alerts, and clean up test resources. |

### 8. expected results

The demo follows a reader from the catalog to a reading view and a loan notification, then shows a draft save using test data. The screens can be checked against the source and, with appropriate access, against API responses or logs. The handover includes the group repository, infrastructure template, build, evidence, and run instructions.

- [Team source, final branch](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/tree/final)
- [Munbetis's Proposal, structure reference](https://munbetis.github.io/fcaj-internship-report/vi/2-proposal/)
