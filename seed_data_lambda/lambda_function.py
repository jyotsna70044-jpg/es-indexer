import json
from datetime import datetime

from dynmo_util import add_item_to_index_bookmark
from data_loader import load_json


def lambda_handler(event, context):
    # Log the event for debugging purposes
    print(f"Received event: {json.dumps(event)}")
    # read data from json file
    index_bookmark_seed_data = load_json()
    print(f"Seed Dynamo Data: {index_bookmark_seed_data}")

    # insert data into dynmo db
    for index_bookmark in index_bookmark_seed_data:
        current_datetime = datetime.now()
        date_string = current_datetime.isoformat()
        index_bookmark['created_at'] = date_string
        index_bookmark['updated_at'] = date_string
        add_item_to_index_bookmark('index_bookmark_details', index_bookmark)

    # Return a dictionary with statusCode and body for API Gateway integration
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json'
        },
        'body': "success"
    }
