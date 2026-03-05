## Usage

1. Save the PhishER email webpage as `.mhtml`
2. Place the `.mhtml` file same with the python script
3. Run: 

python phisher_extractor.py yourfile.mhtml

The script will extract:

- From
- Subject
- To
- Reported Time
- Reported by
- Last Query
- Last Query Found
- Authentication results
- Website URL
- Extracted URLs
- Extracted Domains
- Extracted IPs

Output will be saved to `output.csv`.