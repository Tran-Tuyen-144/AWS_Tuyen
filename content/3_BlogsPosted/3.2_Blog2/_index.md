---
title: "WHY BACKUP STILL MATTERS WHEN AWS DATA IS REPLICATED"
weight: 2
chapter: false
pre: "<b>3.2.</b> "
description: "Replication and backup"
searchTerms: "WHY BACKUP STILL MATTERS WHEN AWS DATA IS REPLICATED"
linkTitle: "Replication and backup"
---


{{< blog_original >}}

This page contains the English summary.

{{< media src="images/baiviet/replication_va_backup.png" alt="Replication and backup" caption="" class="" >}}

## availability and recovery answer different questions

Replication keeps copies of supported data at another location. It can help when an application needs a copy in another Availability Zone or Region. Backup keeps recovery points according to a retention policy. Each design depends on the incident it must handle and how far back a restore may need to go.

## consider an accidental overwrite

Imagine that an operator uploads a damaged version of a book cover. The new version can be replicated, so both locations may contain the replacement. S3 Versioning can retain older versions of the object. AWS Backup can provide another managed recovery path when it is configured for the service. The chosen restore point must predate the accident. Deletion behavior in S3 replication also depends on details such as delete-marker replication.

## plan the recovery before an incident

Recovery point objective (RPO) describes how much recent data loss can be accepted, measured as time. Recovery time objective (RTO) describes how long recovery can take. A team can use these objectives to choose the recovery point frequency, retention period and restore workflow. Permissions and encryption keys must also be available in the environment used for recovery.

## test one restoration

Create a small test object, record its original contents and generate a recovery point. Change the test data and restore the earlier copy to a dedicated location. Compare the restored contents, measure how long the workflow took and document any access errors. This gives the team a repeatable exercise for checking the recovery plan.

## references

- [Amazon S3 replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)
- [Amazon S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html)
- [AWS Backup for Amazon S3](https://docs.aws.amazon.com/aws-backup/latest/devguide/s3-backups.html)
