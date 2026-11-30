---
title: "SECURITY GROUPS AND NETWORK ACLS IN AN AMAZON VPC"
weight: 3
chapter: false
pre: "<b>3.3.</b> "
description: "Security groups and network ACLs"
searchTerms: "SECURITY GROUPS AND NETWORK ACLS IN AN AMAZON VPC"
linkTitle: "Security groups and network ACLs"
---


{{< blog_original >}}

This page contains the English summary.

{{< media src="images/baiviet/security_group_va_network_acl.png" alt="Security groups and network ACLs" caption="" class="" >}}

## choose the layer where the rule belongs

A security group applies to associated resources, such as an EC2 network interface. Its rules allow traffic, and the group is stateful. Response traffic for an allowed connection is handled by connection tracking. A network ACL applies to a subnet boundary. It evaluates numbered allow and deny rules in order, and it is stateless.

## follow a request and its response

Consider a client that sends an HTTPS request to a service on port 443. The security group must admit the request from the intended source. Traffic that crosses the subnet boundary must also satisfy the network ACL. A restrictive ACL needs to allow the return traffic to the client’s ephemeral port range, since inbound and outbound evaluation are separate.

## troubleshoot from the path

Start by identifying the client, destination, protocol and port. Check the route, then verify the security group associated with the destination interface and the network ACL on each subnet boundary the traffic crosses. Look at rule ordering as well as direction. A lower-numbered deny can match before an allow later in the list.

## keep the example small

A sample with one client and one HTTPS endpoint is enough to observe how the two layers behave. Record which control applies to the instance and which applies to its subnet. Use that record to explain the effect of a configuration change before applying it to more resources.

## references

- [Amazon VPC security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html)
- [Amazon VPC network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html)
