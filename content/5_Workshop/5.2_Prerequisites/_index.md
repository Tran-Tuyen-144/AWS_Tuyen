---
title: "Setup and running the project"
weight: 2
chapter: false
pre: "<b>5.2.</b> "
description: "Run the final branch with Node.js and PowerShell."
searchTerms: "Cloud Library React Vite frontend"
---

## prerequisites

Install Git, Node.js **22.12** or later, and npm. You also need an Internet connection. Run the following in PowerShell. If the repository is already available locally, switch to `final` and open its `app` directory.

```powershell
git clone --branch final --single-branch https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem.git
cd CloudLibraryManagementSystem/app
npm ci
npm start
```

Open the URL printed in the terminal, usually `http://127.0.0.1:5173/`. The launcher serves the frontend build and forwards API requests to the shared AWS backend configured in `share.config.json`. That backend must be available for the integrated flows.

## checking the interface

1. Open the catalog, filter by title or category, and open a book.
2. Use an authorized test account to check favorites, progress, or notifications.
3. Use an approved test environment and data for draft saves or loan requests. Write actions in the shared environment can change team data.

- [Run instructions in the final source](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/README.md)
