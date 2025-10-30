#!/usr/bin/env python3
import requests, time, urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

NESSUS_URL = "https://localhost:8834"
ACCESS_KEY = "ACCESS_KEY"
SECRET_KEY = "SECRET_KEY"
SCAN_ID = 1

headers = {"X-ApiKeys": f"accessKey={ACCESS_KEY}; secretKey={SECRET_KEY}", "Content-Type": "application/json"}

r = requests.post(f"{NESSUS_URL}/scans/{SCAN_ID}/export", headers=headers, json={"format": "html"}, verify=False)
token = r.json().get("token")
print(f"[*] Export iniciado, token: {token}")

for _ in range(20):
    s = requests.get(f"{NESSUS_URL}/scans/{SCAN_ID}/export/{token}/status", headers=headers, verify=False)
    if s.json().get("status") == "ready":
        print("[+] Reporte listo para descargar")
        break
    time.sleep(2)

d = requests.get(f"{NESSUS_URL}/scans/{SCAN_ID}/export/{token}/download", headers=headers, verify=False, stream=True)
filename = f"scan_{SCAN_ID}.html"
with open(filename, "wb") as f:
    for chunk in d.iter_content(8192):
        f.write(chunk)
print(f"[✔] Reporte descargado: {filename}")
