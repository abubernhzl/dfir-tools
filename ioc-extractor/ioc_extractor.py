import sys
from modules.webpage_ioc import extract_iocs

if len(sys.argv) < 2:
    print("Usage: python ioc_extractor.py <file>")
    sys.exit()

file_path = sys.argv[1]

try:
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
except:
    print("File not found.")
    sys.exit()

ips, domains, urls = extract_iocs(text)

print("\n=== Clean IOC Extraction ===\n")

print("IP Addresses:")
for ip in ips:
    print(ip)

print("\nDomains:")
for d in domains:
    print(d)

print("\nHTTPS URLs:")
for u in urls:
    print(u)