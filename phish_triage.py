import re

with open("sample_email.eml", "r") as file:
    email_content = file.read()

print("=== AUTOMATED PHISHING TRIAGE REPORT ===\n")

from_header = re.search(r"From:.*", email_content)
return_path = re.search(r"Return-Path:.*", email_content)
auth_results = re.search(r"Authentication-Results:.*", email_content)
urls = re.findall(r"http[s]?://[^\s]+", email_content)
ips = re.findall(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b", email_content)

print(from_header.group(0) if from_header else "From: Not found")
print(return_path.group(0) if return_path else "Return-Path: Not found")
print(auth_results.group(0) if auth_results else "Auth: Not found")

risk = "LOW"
if auth_results and ("spf=fail" in auth_results.group(0) or "dmarc=fail" in auth_results.group(0)):
    risk = "HIGH (Authentication Failed - Likely Spoofed)"

print(f"\n[!] VERDICT / RISK LEVEL: {risk}\n")

print("--- DEFANGED INDICATORS OF COMPROMISE (IOCs) ---")
for url in set(urls):
    print(f"Malicious URL : {url.replace('http', 'hxxp').replace('.', '[.]')}")

for ip in set(ips):
    print(f"Sender IP     : {ip.replace('.', '[.]')}")

print("\n=== END OF REPORT ===")
