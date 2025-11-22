import csv
import io

import boto3


def save_s3_csv_file(bucket, key, csv_string):
    s3 = boto3.client('s3')
    try:
        s3.put_object(Bucket=bucket, Key=key, Body=csv_string)
        print(f"CSV file uploaded to s3://{bucket}/{key}")
    except Exception as e:
        print(f"Error uploading to S3: {e}")


def read_csv_from_s3_boto3(bucket_name, file_key):
    s3 = boto3.client('s3')
    try:
        response = s3.get_object(Bucket=bucket_name, Key=file_key)
        csv_content = response['Body'].read().decode('utf-8')
        # Use io.StringIO to treat the string content as a file
        data_file = io.StringIO(csv_content)
        reader = csv.reader(data_file)
        # Read headers
        headers = next(reader)
        # Read data rows
        data = [row for row in reader]
        return headers, data
    except Exception as e:
        print(f"Error reading CSV from S3: {e}")
        return None, None
