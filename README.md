# Selenium Price Scraper

Simple Python + Selenium project that searches Amazon and saves product titles + prices to `results.csv`.

## Requirements
- Python 3.8+
- Google Chrome installed (or change to `https://www.amazon.com/` if using global site)
- `pip install -r requirements.txt`

## Usage
```bash
# activate virtualenv
pip install -r requirements.txt

# run headless:
python scraper.py --product "laptop" --count 5 --headless

# run with browser visible:
python scraper.py --product "wireless mouse" --count 3
