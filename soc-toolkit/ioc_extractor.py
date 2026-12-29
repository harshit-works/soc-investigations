import re

with open ("sample.txt", "r") as file:
    data = file.read()

ips = re.findall(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', data)
domain = re.findall(r'[A-Za-z]+\.(?:org|com|net)', data)
url = re.findall(r'(?:http|https)://\S+', data)
md5 = re.findall(r'[0-9A-Fa-f]{32}', data)
sha1 = re.findall(r'[0-9A-Fa-f]{40}', data)
sha256 = re.findall(r'[0-9A-Fa-f]{64}', data)
print(ips)
print(domain)
print(url)
print(md5)
print(sha1)
print(sha256)
