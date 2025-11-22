import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')


def fetch_item(table_name, p_val, s_val):
    table = dynamodb.Table(table_name)
    try:
        response = table.get_item(
            Key={
                'index_name': p_val,
                'api_name': s_val
            }
        )
        return response.get('Item')
    except ClientError as e:
        print(f"Error getting item: {e.response['Error']['Message']}")
        return None


def update_item_attrib(table_name, p_val, s_val, attrib_name, attrib_val):
    table = dynamodb.Table(table_name)
    try:
        response = table.update_item(
            Key={
                'index_name': p_val,
                'api_name': s_val
            },
            UpdateExpression="SET #attr = :val",
            ExpressionAttributeNames={
                '#attr': attrib_name
            },
            ExpressionAttributeValues={
                ':val': attrib_val
            },
            ReturnValues="UPDATED_NEW"  # Returns the updated attributes
        )
        print("Update successful:")
        print(response)
    except Exception as e:
        print(f"Error updating item: {e}")
