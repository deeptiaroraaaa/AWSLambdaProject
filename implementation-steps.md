# Implementation Steps

## Step 1 – Create S3 Bucket
An S3 bucket was created to store uploaded files.

## Step 2 – Create DynamoDB Table
A DynamoDB table named `files-metadata` was created with:

Partition Key:
fileID (String)

## Step 3 – Create SNS Topic
An SNS topic was created to send email notifications when files are uploaded.

## Step 4 – Create Lambda Function
A Lambda function named `fileProcessorLambda` was created using Python.

The function performs the following actions:
- Reads the S3 event
- Extracts file name
- Saves metadata to DynamoDB
- Sends SNS notification

## Step 5 – Configure IAM Permissions
Lambda execution role was given permissions for:

- DynamoDB PutItem
- SNS Publish
- CloudWatch Logs

## Step 6 – Add S3 Trigger
The S3 bucket was configured as a trigger for the Lambda function so that whenever a file is uploaded, Lambda is invoked.

## Step 7 – Testing the Project
A test file was uploaded to the S3 bucket.

Results:
- Lambda was triggered
- File metadata was stored in DynamoDB
- SNS email notification was sent
