import requests
r = requests.get("http://scanme.nmap.org", timeout=5)
print("Status:", r.status_code)
print("Final URL:", r.url)
print("Server header:", r.headers.get("Server"))
print("Content-Type:", r.headers.get("Content-Type"))
print("First 200 chars of body:\\n", r.text[:200].replace('\n','\\n'))

Printed output:
Status: 200
Final URL: http://scanme.nmap.org/
Server header: Apache/2.4.7 (Ubuntu)
Content-Type: text/html
First 200 chars of body:\n <!DOCTYPE html>\n<html lang="en">\n<head>\n<title>Go ahead and ScanMe!</title>\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="theme-color" content="#2A0D45">\n<link rel="p

Output:
HTTP/2 200 
date: Tue, 04 Nov 2025 11:31:13 GMT
content-type: application/json
content-length: 177
server: gunicorn/19.9.0
access-control-allow-origin: *
access-control-allow-credentials: true

{
  "headers": {
    "Accept": "*/*", 
    "Host": "httpbin.org", 
    "User-Agent": "MyTestAgent/1.0", 
    "X-Amzn-Trace-Id": "Root=1-6909e3ff-597bb7964254597e3e62e588"
  }
}
HTTP/2 200 
date: Tue, 04 Nov 2025 11:31:15 GMT
content-type: application/json
content-length: 172
server: gunicorn/19.9.0
access-control-allow-origin: *
access-control-allow-credentials: true

{
  "headers": {
    "Accept": "*/*", 
    "Host": "httpbin.org", 
    "User-Agent": "curl/8.5.0", 
    "X-Amzn-Trace-Id": "Root=1-6909e401-335b116d745f246e36759a69"
  }
}