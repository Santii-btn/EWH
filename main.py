from bs4 import BeautifulSoup
import base64
import requests


# url = '#'
# page = requests.get(url)

# print(page)

input('Welcome to ### would you like to sign up? (y/n)')

username = input('Create a username: ')
email = input("Enter you're email: ")
password = input('Create a password: ')
address = input("What is you're address")
single_Log_On = True

password_bytes = password.encode("utf-8")
encoded_password = base64.b64encode(password_bytes)

print(encoded_password)
print(base64.b64decode(encoded_password))