import json
import boto3
from decimal import Decimal
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('WildlifeTracking')

def lambda_handler(event, context):
    try:
        print("EVENT:", event)

        method = event['requestContext']['http']['method']

        # GET DATA
        if method == 'GET':
            response = table.scan()
            return {
                'statusCode': 200,
                'headers': {'Access-Control-Allow-Origin': '*'},
                'body': json.dumps(response['Items'], default=str)
            }

        # POST DATA
        elif method == 'POST':
            body = json.loads(event.get('body', '{}'))

            table.put_item(
                Item={
                    'animal_id': body.get('animal_id'),
                    'timestamp': datetime.utcnow().isoformat(),
                    'lat': Decimal(str(body.get('lat'))),
                    'lon': Decimal(str(body.get('lon')))
                }
            )

            return {
                'statusCode': 200,
                'headers': {'Access-Control-Allow-Origin': '*'},
                'body': json.dumps('Data stored successfully')
            }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': str(e)
        }
