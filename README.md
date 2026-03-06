# AWS Serverless File Processing Project

## Project Overview

This project demonstrates a serverless file processing system using AWS services.  
When a file is uploaded to an Amazon S3 bucket, AWS Lambda is triggered automatically.  
The Lambda function processes the file metadata and stores it in DynamoDB, and an SNS notification is sent via email.

---

## AWS Services Used

- Amazon S3
- AWS Lambda
- Amazon DynamoDB
- Amazon SNS
- AWS IAM
- Amazon CloudWatch

---

## Architecture Flow

1. User uploads a file to S3 bucket.
2. S3 triggers the Lambda function.
3. Lambda reads the file metadata.
4. Metadata is stored in DynamoDB.
5. SNS sends an email notification.

---

## Project Workflow

Upload File → S3 Bucket → Lambda Trigger → DynamoDB Storage → SNS Email Notification