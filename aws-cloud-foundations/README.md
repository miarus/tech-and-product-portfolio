# AWS Academy Cloud Foundations — Course Overview & Labs

## Overview
This repository documents my key learnings and hands-on lab work from the **AWS Academy Cloud Foundations** study unit, aligned with the **AWS Certified Cloud Practitioner** certification.

The course covered core AWS cloud concepts, cloud economics, security, networking, compute, storage, databases, and scalable cloud architecture.

---

## Core AWS Services & Concepts Covered
* **Security & Identity:** AWS IAM, Shared Responsibility Model, Principle of Least Privilege, Security Groups
* **Networking:** Amazon VPC, Public & Private Subnets, Route Tables, Internet Gateways, NAT Gateways
* **Compute:** Amazon EC2, Elastic Load Balancing (ELB), Amazon EC2 Auto Scaling
* **Storage:** Amazon S3, Amazon EBS
* **Databases:** Amazon RDS (Relational Database Service)
* **Monitoring & Architecture:** Amazon CloudWatch, AWS Well-Architected Framework, Cloud Economics & Pricing Models

---

## Hands-On Labs Summary

### 1. Introduction to AWS IAM (Security & Access Management)
* Configured IAM users, groups, and permission policies to enforce role-based access control (RBAC).
* Practiced applying the **Principle of Least Privilege** to ensure users only have the permissions required for their specific tasks.

### 2. Build Your VPC and Launch a Web Server (Networking)
* Designed and configured a custom **Amazon VPC** with both public and private subnets across Availability Zones.
* Set up an Internet Gateway, route tables, and security groups to control inbound/outbound traffic and launch a web server securely.

### 3. Introduction to Amazon EC2 (Compute)
* Launched, configured, and monitored a Linux-based virtual server using **Amazon EC2**.
* Managed instance types, security group rules, and basic lifecycle operations (stopping, resizing, and monitoring instance status).

### 4. Working with Amazon EBS (Storage)
* Created, attached, and configured **Elastic Block Store (EBS)** volumes for persistent block-level storage on EC2 instances.
* Practiced creating snapshots for data backup and recovery.

### 5. Build a Database Server (Databases)
* Deployed a managed relational database using **Amazon RDS** inside a private subnet for improved security.
* Configured database security groups to allow controlled communication strictly between the web application tier and the database tier.

### 6. Scale and Load Balance Your Architecture (High Availability)
* Configured an **Application Load Balancer (ALB)** and **Auto Scaling Group** to distribute incoming traffic and automatically adjust compute capacity based on demand.
* Monitored system performance and scaling triggers using **Amazon CloudWatch**.

---

## Key Takeaways: Security & Business Value
Beyond technical configuration, my main focus during the study unit was understanding how cloud architecture supports security, governance, and business scalability:
* **Security by Design:** Separating public-facing web tiers from private database tiers and enforcing strict IAM policies significantly reduces the attack surface.
* **Shared Responsibility Model:** Understanding the clear boundary between AWS’s responsibility (*security of the cloud*) and the customer’s responsibility (*security in the cloud*) is essential for GRC and compliance.
* **Cost & Scalability:** Moving from fixed infrastructure to elastic, pay-as-you-go services (such as Auto Scaling and managed RDS) enables organizations to align IT costs directly with actual business demand.
