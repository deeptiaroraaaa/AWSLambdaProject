## Architecture

The project follows a serverless architecture using AWS services.

Flow:

User Upload File
        ↓
     Amazon S3
        ↓
  S3 Event Trigger
        ↓
   AWS Lambda
        ↓
 Amazon DynamoDB
        ↓
   Amazon SNS
        ↓
   Email Notification
