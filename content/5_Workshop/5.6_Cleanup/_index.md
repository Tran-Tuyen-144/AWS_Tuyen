---
title: "Closing the workshop"
weight: 6
chapter: false
pre: "<b>5.6.</b> "
description: "Stop the development session and handle test data within scope."
searchTerms: "Cloud Library React Vite frontend"
---

## on the development machine

1. Press `Ctrl+C` in the terminal running `npm start` or Vite.
2. Retain the build and checksum needed for handover. After keeping the required copy, the local `dist/` directory can be removed and recreated with `npm run build`.
3. Capture only the test data needed for your evidence and sign out of the test account.

## in the shared environment

The walkthrough uses existing infrastructure. If you created approved test records, remove only those records through the team's authorized process. The team operations owners manage changes to shared buckets, tables, user pools, and distributions.


## cost control during testing

A local frontend can send requests to the shared AWS backend. Prefer read actions and small test datasets when checking the interface. When the team estimates a separate test environment, record API request count, Lambda duration, S3 storage, and CloudFront traffic, then reconcile the estimate with the corresponding environment's monitoring data.

- [Team source and operations guide](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/README.md)
