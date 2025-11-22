import requests


def search_product_details(base_url, page, size):
    url = f'{base_url}/search'
    params = {
        "page": page,
        "size": size
    }
    headers = {}
    payload = {}
    response = requests.get(url, headers=headers, data=payload, params=params)
    # response = requests.request("GET", url, headers=headers, data=payload, params=params)
    response.raise_for_status()
    return response.json()


def add_product_details(base_url, product_details):
    url = f'{base_url}/products'
    headers = {}
    payload = product_details
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    return response.json()
