---
title: "HIGH AVAILABILITY AND FAULT TOLERANCE ON AWS"
weight: 1
chapter: false
pre: "<b>3.1.</b> "
description: "HA and fault tolerance"
searchTerms: "HIGH AVAILABILITY AND FAULT TOLERANCE ON AWS"
linkTitle: "HA and fault tolerance"
---


{{< blog_original >}}

This page contains the English summary.

{{< media src="images/baiviet/ha_va_ft_tren_aws.png" alt="HA and fault tolerance" caption="" class="" >}}

## start with what the user experiences

Suppose a library website has two application instances. If one instance stops responding, a load balancer can route subsequent requests to a healthy instance. A request already in flight can fail during the incident. A practical availability review asks how many requests were affected, how long it took to detect the fault, and how quickly visitors could use the site again.

## define the failure you want to handle

High availability (HA) focuses on keeping downtime low. Redundancy across Availability Zones, health checks and failover can reduce the impact when one component fails. Fault tolerance (FT) describes continued service through a specified failure, within the behavior the design promises. The outcome depends on the test scenario and service requirement. For example, a design may aim to keep receiving reads while one worker fails, but need additional safeguards to preserve in-progress writes.

## look at the database behavior

An Amazon RDS Multi-AZ DB instance can fail over to a synchronous standby in another Availability Zone. During failover, a client may have to reconnect or retry. This makes it a useful example of high availability. Testing should include the client behavior and the delay before it can resume useful work. In the application, retrying an operation that creates a loan should also avoid creating a duplicate loan.

## turn architecture into tests

For a student project, start with one important action. Define an acceptable interruption, then verify both the service recovery and the user-visible result. Useful observations include the length of the interruption, how many requests failed, and whether an action can be safely repeated. These results make the availability claim more specific than a list of AWS services.

## references

- [AWS Well-Architected Reliability Pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html)
- [Amazon RDS Multi-AZ deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html)
