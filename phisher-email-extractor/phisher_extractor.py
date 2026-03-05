import pandas as pd
from email.parser import BytesParser
from bs4 import BeautifulSoup
import os
import re

# -----------------------------
# Configuration
# -----------------------------

import sys

if len(sys.argv) < 2:
    print("Usage: python phisher_extractor.py <mhtml_file>")
    sys.exit()

file_path = sys.argv[1]

# -----------------------------
# Read MHTML file
# -----------------------------

with open(file_path, 'rb') as file:
    msg = BytesParser().parse(file)

html_content = None

for part in msg.walk():
    if part.get_content_type() == 'text/html':
        html_content = part.get_payload(decode=True).decode('utf-8', errors='ignore')
        break

if not html_content:
    print("Could not extract HTML from file.")
    exit()

# -----------------------------
# Parse HTML
# -----------------------------

soup = BeautifulSoup(html_content, 'html.parser')

# -----------------------------
# Extract From Name
# -----------------------------

from_name = "N/A"

from_name_tag = soup.select_one(
    '#MessageDetail_ContactList > div:nth-child(2) > div.tooltip-trigger > a'
)

if from_name_tag:
    from_name = from_name_tag.text.strip()

print("From Name:", from_name)

# -----------------------------
# Extract From Email
# -----------------------------

from_email = "N/A"

from_email_tag = soup.select_one(
    '#MessageDetail_ContactList > div:nth-child(3) > div.tooltip-trigger > a'
)

if from_email_tag:
    from_email = from_email_tag.text.strip()

print("From email:", from_email)

from_combined = f"{from_name} {from_email}"

# -----------------------------
# Extract Subject
# -----------------------------

subject = "N/A"

subject_tag = soup.find('div', class_='MessageDetails_subject_UgjSp')

if subject_tag:
    subject = subject_tag.get_text(strip=True)

print("Subject:", subject)

# -----------------------------
# Extract To
# -----------------------------

to_value = "N/A"

to_tag = soup.find('td', class_='HeaderDetails_name_ErW4O', string='To')

if to_tag:
    to_value = to_tag.find_next(
        'td', class_='HeaderDetails_value_izSOv'
    ).get_text(strip=True)

print("To:", to_value)

# -----------------------------
# Extract Reported Time
# -----------------------------

reported = "N/A"

reported_element = soup.select_one("div.MessageDetails_from_o4xEf")

if reported_element:
    reported = reported_element.text.strip()

print("Reported Time:", reported)

# -----------------------------
# Extract Reported By
# -----------------------------

reported_by_name = "N/A"
reported_by_email = "N/A"

reported_by_tag = soup.find(id='MessageDetail_ReportedByName')

if reported_by_tag:
    reported_by_name = reported_by_tag.contents[0].strip()

reported_by_email_tag = soup.select_one(
    "#MessageDetail_ReportedByName a.MessageDetails_filterLink_uRTnt"
)

if reported_by_email_tag:
    reported_by_email = reported_by_email_tag.text.strip()

reported_by_combined = f"{reported_by_name} {reported_by_email}"

print("Reported by:", reported_by_combined)

# -----------------------------
# Extract Last Query
# -----------------------------

last_query = "N/A"

last_query_tag = soup.select_one(
    '#MessageInfoPanel_Actions > div:nth-child(5) > div.MessageInfoPanel_queryInfoSection_cfAPn > div:nth-child(2)'
)

if last_query_tag:
    last_query = last_query_tag.text.strip().replace("Last Query: ", "")

print("Last Query:", last_query)

# -----------------------------
# Extract Last Query Found
# -----------------------------

last_query_found = "N/A"

last_query_found_tag = soup.select_one(
    '#MessageInfoPanel_Actions > div:nth-child(5) > div.MessageInfoPanel_queryInfoSection_cfAPn > div:nth-child(3)'
)

if last_query_found_tag:
    last_query_found = last_query_found_tag.text.strip().replace(
        "Last Query Found: ", ""
    )

print("Last Query Found:", last_query_found)

# -----------------------------
# Extract Authentication Result
# -----------------------------

authentication_ori_result = "N/A"

authentication_ori_tag = soup.find(
    'td', class_='HeaderDetails_name_ErW4O', string='Authentication-Results-Original'
)

if authentication_ori_tag:
    authentication_ori_result = authentication_ori_tag.find_next_sibling(
        'td', class_='HeaderDetails_value_izSOv'
    ).get_text(strip=True)

print("Authentication Result:", authentication_ori_result)

# -----------------------------
# Extract URL from MHTML
# -----------------------------

with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
    html_text = file.read()

url_match = re.search(r'Content-Location: (.*?)\n', html_text)

url = "N/A"

if url_match:
    url = url_match.group(1)

print("URL:", url)

# -----------------------------
# IOC Extraction
# -----------------------------

email_text = soup.get_text(separator=" ")

# URLs
url_pattern = r'https?://[^\s<>"]+|www\.[^\s<>"]+'
urls = list(set(re.findall(url_pattern, email_text)))

# Domains
domain_pattern = r'\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b'
domains = list(set(re.findall(domain_pattern, email_text)))

# IPs
ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
ips = list(set(re.findall(ip_pattern, email_text)))

print("Extracted URLs:", urls)
print("Extracted Domains:", domains)
print("Extracted IPs:", ips)

# -----------------------------
# Save Results
# -----------------------------

rows = []

# metadata row
rows.append({
    'From': from_combined,
    'Subject': subject,
    'To': to_value,
    'Reported': reported,
    'Reported by': reported_by_combined,
    'Last Query': last_query,
    'Last Query Found': last_query_found,
    'Authentication Result': authentication_ori_result,
    'URL': url,
    'IOC Type': '',
    'IOC Value': ''
})

# domains
for domain in domains:
    rows.append({
        'From': '',
        'Subject': '',
        'To': '',
        'Reported': '',
        'Reported by': '',
        'Last Query': '',
        'Last Query Found': '',
        'Authentication Result': '',
        'URL': '',
        'IOC Type': 'Domain',
        'IOC Value': domain
    })

# ips
for ip in ips:
    rows.append({
        'From': '',
        'Subject': '',
        'To': '',
        'Reported': '',
        'Reported by': '',
        'Last Query': '',
        'Last Query Found': '',
        'Authentication Result': '',
        'URL': '',
        'IOC Type': 'IP',
        'IOC Value': ip
    })

df = pd.DataFrame(rows)

output_file = "output.csv"

df.to_csv(output_file, index=False, encoding='utf-8-sig')

print(f"\nData saved to {output_file}")

csv_file_path = os.path.abspath(output_file)

os.startfile(csv_file_path)