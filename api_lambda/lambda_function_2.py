import json
from api_util import add_product_details
from data_transform import csv_to_json
from s3_util import read_csv_from_s3_boto3


def lambda_handler(event, context):
    # Log the event for debugging purposes
    print(f"Received event: {json.dumps(event)}")

   #read s3 product.csv
    bucket = "jyotsna-sam-data-project"
    key = "data_lake/bronze/product.csv"
    headers, csv_data = read_csv_from_s3_boto3(bucket, key)
    print(f"headers: {headers}")
    print(f"data: {csv_data}")
    #convert csv to json
    product_details = csv_to_json(headers,csv_data)
    print(f"json_data: {product_details}")
    #adding product to the api
    base_url = "http://127.0.0.1:5000"
    add_product_details(base_url, product_details)



