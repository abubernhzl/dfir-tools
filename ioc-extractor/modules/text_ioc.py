import re


def extract_text_iocs(file_path):

    with open(file_path, "r", errors="ignore") as f:
        content = f.read()

    ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
    domain_pattern = r'\b[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'
    email_pattern = r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'

    ips = set(re.findall(ip_pattern, content))
    domains = set(re.findall(domain_pattern, content))
    emails = set(re.findall(email_pattern, content))

    print("\n=== Text IOC Extraction ===\n")

    for d in domains:
        print(f"Domain\t{d}")

    for ip in ips:
        print(f"IP\t{ip}")

    for e in emails:
        print(f"Email\t{e}")