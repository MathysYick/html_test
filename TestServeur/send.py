import urllib.request
import time

i = 0

print("Send.py started")
while True:
    value = str(i)

    req = urllib.request.Request(
        "http://localhost:8000/update",
        data=value.encode(),
        method="POST"
    )

    urllib.request.urlopen(req)

    print("Sent:", value)

    i += 1
    time.sleep(1)