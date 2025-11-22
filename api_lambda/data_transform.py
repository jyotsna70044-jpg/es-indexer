import io
import json
import csv


def json_to_csv(json_data):
    try:
        if isinstance(json_data, str):
            data = json.loads(json_data)
        else:
            data = json_data
        # Define the fieldnames (column headers)
        field_names = ["id", "name", "price", "description"]
        # 2. Format data as CSV string
        csv_buffer = io.StringIO()
        writer = csv.DictWriter(csv_buffer, fieldnames=field_names)
        writer.writeheader()
        writer.writerows(data)
        csv_string = csv_buffer.getvalue()
        return csv_string
    except Exception as e:
        print(f"An error occurred: {e}")


def csv_to_json(headers,csv_data):
    list_of_dictionaries = [dict(zip(headers, row)) for row in csv_data]
    return list_of_dictionaries
