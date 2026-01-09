# 📊 Competitor Pricing Analysis Project

## 🎯 Project Overview
A comprehensive data analysis pipeline that monitors, analyzes, and optimizes pricing strategies for e-commerce stores by tracking competitor pricing data.

Business Problem: E-commerce stores struggle to set optimal prices without visibility into competitor pricing strategies, leading to lost sales or reduced profit margins.

Solution: Automated competitor price tracking + data-driven pricing recommendations.

## Output
![Result](charts/img.png)
## Model results
![Result](charts/full.PNG)

## 🔄 Complete Workflow
### Phase 1: Data Collection (Scraping)
Tools Used: Python, BeautifulSoup4/Selenium, Requests
Process:

### Target Identification: Selected two major perfume e-commerce stores:

- Palmarosa (premium/luxury focus)

- Riha (mass-market focus)

### Data Scraped per Product:

- Product name & brand

- Current price

- Original price (if discounted)

- Discount percentage

- Product category

- Product URL

## Technical Implementation:

- scraper_palmarosa.py: Handles Palmarosa's website structure

- scraper_riha.py: Customized for Riha's HTML structure

- Rate limiting implemented to respect website policies

- Error handling for failed requests

### Data Collected:

- Palmarosa: 120+ perfume products

- Riha: 95+ perfume products

### Phase 2: Data Cleaning & Preparation
Process in analysis.ipynb:

- Data Loading: Import raw CSV files

Cleaning Steps:

- Remove duplicates & null values

- Standardize currency (all prices in DH)

- Convert price strings to numeric values

- Handle missing discount values

- Categorize products by price segments

Feature Engineering:

- Calculated actual price after discount

- Created price segments: Budget (<200), Mid (200-600), Premium (600+)

- Added competitor flag for analysis

- Calculated price gaps between stores

### Phase 3: Exploratory Data Analysis (EDA)
Key Analyses Performed:

1. Price Distribution Analysis
- Histograms of price ranges for both stores

- Box plots to identify outliers

- Price density curves

2. Discount Strategy Analysis
- Percentage of discounted products per store

- Average discount per price segment

- Correlation between price and discount percentage

3. Competitive Positioning
- Scatter plots: Price vs Discount

- Market gap analysis

- Price overlap identification

## 🛠️ Technical Stack
Programming & Data Science:
- Python 3.9+

- Data Scraping: Selenium

- Pandas - Data manipulation

- NumPy - Numerical computations

- Matplotlib/Seaborn - Data visualization

- Jupyter Notebook - Interactive analysis

## 🚀 Project Structure

- ├── 📄 scraper_palmarosa.py          # Web scraper for Palmarosa store
- ├── 📄 scraper_riha.py               # Web scraper for Riha store
- ├── 📄 analysis.ipynb                # Complete data analysis notebook
- ├── 📄 report.pdf                    # Final business report
- ├── 📄 recommendations.xlsx          # Actionable pricing decisions
- └── README.md
