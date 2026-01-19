import boto3
import sys

sns = boto3.client('sns', endpoint_url='http://localhost:4566', region_name='us-east-1',
                   aws_access_key_id='test', aws_secret_access_key='test')

if len(sys.argv) > 1:
    message = sys.argv[1]
else:
    message = "Messaggio di test"

topics = sns.list_topics()
for topic in topics['Topics']:
    if 'email-topic' in topic['TopicArn']:
        topic_arn = topic['TopicArn']
        break

print(f"Invio messaggio: {message}")

response = sns.publish(TopicArn=topic_arn, Message=message)

print("Messaggio inviato!")
