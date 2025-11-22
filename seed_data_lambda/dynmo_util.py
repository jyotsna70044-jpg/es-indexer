import boto3

dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')


def add_item_to_index_bookmark(table_name, item_data):
    table = dynamodb.Table(table_name)
    # insert items
    response = table.put_item(
        Item=item_data
    )
    print("Item inserted successfully:")
    print(response)
