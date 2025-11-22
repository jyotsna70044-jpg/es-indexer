import json


def load_json():
    with open('dynmo_seed_data.json', 'r') as f:
        data_list = json.load(f)
    return data_list
