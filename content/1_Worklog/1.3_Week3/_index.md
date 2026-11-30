---
title: "Week 3 · Reading IPv4 routes in a VPC"
weight: 3
chapter: false
pre: "<b>1.3.</b> "
description: "5–9 Oct 2026"
searchTerms: "IPv4 VPC NAT gateway subnet subnetting EC2"
linkTitle: "Week 3"
---

5–9 Oct 2026

## work and results

| Activity or date | What I reviewed or did | Outcome |
| --- | --- | --- |
| Diagram | I identified a private EC2 subnet, a NAT gateway in a public subnet and the internet gateway. | I could point to the subnet and route table before tracing packets. |
| Route tables | I followed the private subnet’s `0.0.0.0/0` route to NAT and the public subnet route to the internet gateway. | I recorded each next hop in the diagram. |
| Scope | I reviewed the EC2 example alongside the static-site workshop. | I could explain why the chosen workshop uses S3 and CloudFront to serve files. |

## takeaway

The route study was diagram-based. The example did not require a new AWS environment.

## evidence

{{< media src="images/worklog/tuan_3_bang_dinh_tuyen_ipv4.png" alt="IPv4 routes in the example" caption="IPv4 routes in the example" class="" >}}
