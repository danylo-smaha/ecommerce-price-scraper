# E-Commerce Price & Product Scraper (Python)

Automated web scraper built with Python (`requests`, `BeautifulSoup4`, `pandas`) to extract product catalogs, pricing, stock availability, and direct URLs from e-commerce websites and export clean, ready-to-use datasets to **Excel (`.xlsx`)** and **CSV**.

## Key Features
- **Multi-page pagination:** Automatically iterates through catalog pages with configurable limits.
- **Anti-block headers & rate limiting:** Uses browser `User-Agent` headers and polite request delays.
- **Clean data export:** Generates structured `.xlsx` and `.csv` reports using `pandas` and `openpyxl`.
- **UTF-8 encoding support:** Handles special currency symbols and international characters without corruption.

## Tech Stack
- **Python 3.12+**
- **Requests & BeautifulSoup4** — HTTP requests and HTML DOM parsing
- **Pandas & OpenPyXL** — Data structuring and Excel/CSV export

## Quick Start

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/ecommerce-price-scraper.git](https://github.com/YOUR_USERNAME/ecommerce-price-scraper.git)
   cd ecommerce-price-scraper

2. Create a virtual environment and install dependencies:
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt

3. Run the scraper:
   python scraper.py

## Sample Output
- The script generates scraped_products.xlsx and scraped_products.csv containing:Title | Price | Availability | URL
