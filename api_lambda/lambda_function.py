import time
from datetime import date
import json
from dynmo_util import fetch_item, update_item_attrib
from api_util import search_product_details
from data_transform import json_to_csv
from s3_util import save_s3_csv_file



def lambda_handler(event, context):
    # Log the event for debugging purposes
    print(f"Received event: {json.dumps(event)}")
    # fetch index details
    table_name = 'index_bookmark_details'
    p_val = 'usa01'
    s_val = 'search'
    item = fetch_item('index_bookmark_details', 'usa01', 'search')
    print(item)
    base_url = item['base_url']  # bring from s3 file
    page = int(item['page'])
    size = int(item['size'])
    resource_name = item['resource_name']
    helper(table_name,resource_name, p_val, s_val, base_url, page, size)
    # Return a dictionary with statusCode and body for API Gateway integration
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json'
        },
        'body': "success"
    }


def helper(table_name,resource_name, p_val, s_val, base_url, page, size):
    # call api to get data
    while True:
        response_body = search_product_details(base_url, page, size)
        if len(response_body) == 0:
            break
        # convert data
        products_csv_str = json_to_csv(response_body)

        # save in s3


        today = date.today()
        year = today.year
        month = today.month
        day = today.day
        tms = int(time.time() * 1000)
        bucket = "jyotsna-sam-data-project"
        key = f"data_lake/bronze/{year}/{month}/{day}/{p_val}/{resource_name}/{resource_name}-{tms}.csv"
        save_s3_csv_file(bucket, key, products_csv_str)
        # update page with current page+1
        page = page + 1
        update_item_attrib(table_name, p_val, s_val, 'page', page)
