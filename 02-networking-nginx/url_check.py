import urllib.request

url = "https://google.com"
response = urllib.request.urlopen(url)
print("Website:", url)
print("Status Code:", response.getcode())
