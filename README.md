# Company Website Scraper

## Overview

This project is a lightweight web scraper built to extract **structured company information** from a public company website.

The scraper takes a **single input URL** and converts unstructured website content into a **clean, decision-usable Company Information Record**, while being transparent about any limitations such as JavaScript-rendered content.

The goal of this project is **not to scrape everything**, but to demonstrate **reliable, honest, and structured extraction**.

---

## Objective

- **Input:** One company website URL  
- **Output:** A structured JSON file containing company details

The scraper attempts to extract:
- Company identity
- Business summary clues
- Key pages (About, Services, Careers, etc.)
- Social presence (if available)
- Contact information (email, phone)
- Metadata about the scraping process

---

## Tech Stack

- **Language:** Python 3
- **Libraries Used:**
  - `requests` – HTTP requests
  - `beautifulsoup4` – HTML parsing
  - `re` – Regex for email and phone detection
  - `json` – Structured output
  - `datetime` – Timestamping

---

## Project Structure

company_scraper/
├── scraper.py # Main scraper script
├── output.json # Generated structured output
├── requirements.txt # Project dependencies
└── README.md # Documentation

## Installation
Step 1: Download or clone the project
git clone <repository-url>
cd company_scraper


(Alternatively, download the ZIP file and extract it.)

Step 2: Install dependencies
pip install -r requirements.txt

How to Run the Scraper

Run the scraper by passing a company website URL as input:

python scraper.py https://deepthought.education/

Output

After execution, the scraper generates a file named:

output.json

This file contains the structured Company Information Record extracted from the website

## Scraping Rules Followed:

1. Only publicly accessible pages are scraped

2. No login or authentication is required

3. Crawl depth limited to homepage + key internal pages

4. Maximum pages kept within 10–15

5. No data is guessed or fabricated


## Handling Limitations:

Some websites use JavaScript-rendered navigation, footers, or contact forms.
In such cases:

Social links or contact details may not be visible in static HTML

The scraper reports "not found" instead of guessing

All limitations are clearly logged in the metadata section

This ensures truthful and resilient extraction, as required by the task.


## Demo Runs

The scraper was tested on the following website:

https://deepthought.education/

The scraper successfully generated structured JSON output.


## Conclusion

This project demonstrates:

Clean and readable code

Structured data extraction

Robust fallback handling

Honest reporting of limitations

The scraper is designed to work reliably across different website structures while maintaining correctness and transparency.

