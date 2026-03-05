import re

def extract_iocs(text):

    # -------------------------
    # Extract IP addresses
    # -------------------------
    ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
    ips = set(re.findall(ip_pattern, text))

    valid_ips = []
    for ip in ips:
        parts = ip.split(".")
        if all(0 <= int(p) <= 255 for p in parts):
            if not ip.startswith("255"):
                valid_ips.append(ip)

    # -------------------------
    # Extract HTTPS URLs
    # -------------------------
    url_pattern = r'https://[^\s"\'<>]+'
    urls = set(re.findall(url_pattern, text))

    clean_urls = []
    for u in urls:
        if "." in u and not u.endswith("="):
            clean_urls.append(u)

    # -------------------------
    # Extract Domains
    # -------------------------
    domain_pattern = r'\b[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'
    domains = set(re.findall(domain_pattern, text))

    ignore_words = [
        "button","flatpickr","navbar","tooltip","textarea",
        "input","progress","icon","image","dropdown",
        "pagination","modal","carousel","notification",
        "taginput","datepicker","checkbox"
    ]

    ignore_ext = (
        ".css",".png",".svg",".jpg",".jpeg",".gif",".woff",".ttf",".ico"
    )

    clean_domains = []

    for d in domains:

        if d.endswith(ignore_ext):
            continue

        if any(word in d for word in ignore_words):
            continue

        if d.count(".") > 4:
            continue

        clean_domains.append(d.lower())

    return valid_ips, clean_domains, clean_urls