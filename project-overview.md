# Project Explanation

This project implements an event-driven architecture using AWS serverless services.

The goal of the project is to automatically process files uploaded to an S3 bucket without managing any servers.

Whenever a file is uploaded to the S3 bucket, an event notification triggers an AWS Lambda function. The Lambda function processes the file information such as the file name and upload time.

This information is stored in a DynamoDB table for record keeping. Additionally, an SNS notification is sent to notify that a new file has been uploaded.

This system is fully serverless and scalable.
