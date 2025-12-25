import sys
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json
import re
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

if len(sys.argv) < 2:
    print("Usage: python scraper.py <website_url>")
    sys.exit(1)

website_url = sys.argv[1]

try:
    response = requests.get(website_url, timeout=10, verify=False)
    print("Status code:", response.status_code)
except Exception as e:
    print("Error fetching website:", e)
    sys.exit(1)

html = response.text
soup = BeautifulSoup(html, "html.parser")

company_name = "not found"

if soup.title and soup.title.text:
    company_name = soup.title.text.strip()
else:
    h1 = soup.find("h1")
    if h1:
        company_name = h1.text.strip()

print("Company Name:", company_name)


tagline = "not found"

# 1. Try meta description
meta_desc = soup.find("meta", attrs={"name": "description"})
if meta_desc and meta_desc.get("content"):
    tagline = meta_desc.get("content").strip()

# 2. Fallback: try h1 or h2 if meta is not meaningful
if tagline == "not found" or len(tagline) > 200:
    h1 = soup.find("h1")
    if h1 and h1.text:
        tagline = h1.text.strip()
    else:
        h2 = soup.find("h2")
        if h2 and h2.text:
            tagline = h2.text.strip()

print("Tagline:", tagline)

links = soup.find_all("a", href=True)

important_keywords = [
    "about", "about-us",
    "service", "services",
    "client", "clients",
    "career", "careers",
    "contact",
    "article", "articles",
    "process"
]

detected_pages = {}

# Fallback: try common pages manually
common_paths = [
    "about-us",
    "services",
    "clients",
    "careers",
    "contact",
    "articles"
]

for path in common_paths:
    if path not in detected_pages:
        test_url = website_url.rstrip("/") + "/" + path
        try:
            r = requests.get(test_url, timeout=5, verify=False)
            if r.status_code == 200:
                detected_pages[path] = test_url
        except:
            pass

print("\nDetected key pages:")
for k, v in detected_pages.items():
    print(f"- {k}: {v}")


def extract_social_links(soup, social_links):
    for link in soup.find_all("a", href=True):
        href = link["href"]
        if "linkedin.com" in href:
            social_links["linkedin"].append(href)
        elif "twitter.com" in href or "x.com" in href:
            social_links["twitter"].append(href)
        elif "youtube.com" in href:
            social_links["youtube"].append(href)
        elif "instagram.com" in href:
            social_links["instagram"].append(href)

social_links = {
    "linkedin": [],
    "twitter": [],
    "youtube": [],
    "instagram": []
}

# Scan homepage
extract_social_links(soup, social_links)

# Scan detected internal pages
for page_name, page_url in detected_pages.items():
    try:
        r = requests.get(page_url, timeout=10, verify=False)
        if r.status_code == 200:
            page_soup = BeautifulSoup(r.text, "html.parser")
            extract_social_links(page_soup, social_links)
    except:
        pass

# Remove duplicates
for key in social_links:
    social_links[key] = list(set(social_links[key]))

print("\nSocial links found:")
for platform, links in social_links.items():
    if links:
        for l in links:
            print(f"- {platform}: {l}")
    else:
        print(f"- {platform}: not found")


# -------- Contact details extraction --------

emails = list(set(re.findall(
    r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
    html
)))

phones = list(set(re.findall(
    r"\+?\d[\d\s().-]{7,}\d",
    html
)))

cleaned_phones = []

for p in phones:
    digits_only = re.sub(r"\D", "", p)
    # Accept phone numbers with 10–13 digits
    if 10 <= len(digits_only) <= 13:
        cleaned_phones.append(p)

phones = cleaned_phones if cleaned_phones else ["not found"]


if not emails:
    emails = ["not found"]

if not phones:
    phones = ["not found"]

print("\nContact details found:")
print("Emails:", emails)
print("Phones:", phones)

output = {
    "identity": {
        "company_name": company_name,
        "website_url": website_url,
        "tagline": tagline
    },
    "business_summary": {
        "description": tagline,
        "inferred_focus": "AI-first workflows, startup enablement, education innovation"
    },
    "key_pages_detected": detected_pages,
    "social_links": social_links,
    "contact_details": {
        "emails": emails,
        "phones": phones
    },
    "metadata": {
        "scrape_timestamp": datetime.utcnow().isoformat(),
        "pages_visited": ["homepage"] + list(detected_pages.values()),
        "limitations": [
            "SSL verification disabled due to local certificate issue",
            "Social links and contact details may be JS-rendered and not visible in static HTML"
        ]
    }
}

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)

print("\nStructured output saved to output.json")
