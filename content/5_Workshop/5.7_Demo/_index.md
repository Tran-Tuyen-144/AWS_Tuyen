---
title: "Cloud Library demo"
weight: 7
chapter: false
pre: "<b>5.7.</b> "
description: "Internship frontend evidence, demo video and final source."
searchTerms: "project video MP4 audio frontend React Gemini"
---

{{< section_link ref="/5_Workshop/5.5_Validation" text="See the deployed personal lab and the HTTP results recorded on 29 November 2026" >}}

## team project evidence

Cloud Library Management System is a team project for browsing and reading books, tracking loans and managing library workflows. The video illustrates the frontend context for my internship. My focus was the React and Vite interface, including book browsing, loan notifications, draft interactions and the reader experience.

{{< demo_video label="Cloud Library Management System demo" download="Download the demo video (MP4)" >}}

## notes from the final source

| Where to review | What it shows |
| --- | --- |
| `app/src/` | React interface and the routes or views for readers, authors and administrators |
| `app/src/pages/ReaderAudioPlayer.jsx` | Splits reader text into segments and uses the browser's speech synthesis |
| `app/src/services/voiceService.js` | Browser voice support and an optional API path for receiving an audio URL |
| `app/server/` and `app/infra/` | Team backend and AWS infrastructure, including API Gateway, Lambda, DynamoDB, S3, Cognito and CloudFront |

Earlier frontend work used demo data for local verification. The final repository describes the team's shared AWS backend and Gemini integration. It is used here as a reference for the delivered code, outside the worklog cutoff of 27 November.

[Cloud Library final source · d9d2cd2](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/tree/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1)
