import boto3
import json

sqs = boto3.client('sqs', endpoint_url='http://localhost:4566', region_name='us-east-1',
                   aws_access_key_id='test', aws_secret_access_key='test')

queue_url = sqs.get_queue_url(QueueName='email-queue')['QueueUrl']

print("Ricezione messaggi...")

response = sqs.receive_message(QueueUrl=queue_url, MaxNumberOfMessages=10, WaitTimeSeconds=20)

if 'Messages' in response:
    for msg in response['Messages']:
        body = msg['Body']
        print(f"Messaggio ricevuto: {body}")
        
        try:
            body_json = json.loads(body)
            if 'Message' in body_json:
                print(f"Contenuto: {body_json['Message']}")
        except:
            pass
        
        sqs.delete_message(QueueUrl=queue_url, ReceiptHandle=msg['ReceiptHandle'])
        print("Messaggio eliminato")
else:
    print("Nessun messaggio")
