import json
import boto3
import datetime

dynamodb = boto3.resource('dynamodb')
sns = boto3.client('sns')

table = dynamodb.Table('files-metadata')

topic_arn = "arn:aws:sns:ap-south-1:029139773945:AWSTopic:3aa6de5e-f538-4bf5-a271-14816dbc54a1"

def lambda_handler(event, context):

    print("Event received:", event)

    if 'Records' not in event:
        return {
            'statusCode': 200,
            'body': json.dumps('No Records found')
        }

    for record in event['Records']:

        if 's3' in record:

            bucket = record['s3']['bucket']['name']
            key = record['s3']['object']['key']

            upload_time = str(datetime.datetime.now())

            table.put_item(
                Item={
                    'fileID': key,
                    'fileName': key,
                    'uploadTime': upload_time
                }
            )

            sns.publish(
                TopicArn=topic_arn,
                Message=f"New file uploaded: {key}"
            )

            print("File processed:", key)

    return {
        'statusCode': 200,
        'body': json.dumps('Success')
    }
