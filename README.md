# Datahut Science Assignment

## Overview

This project is a solution to the Datahut Science Assignment. The objective was to scrape, clean and analyze pricing data from the Adidas India men's footwear catalogue. The project is divided into three parts:

- Problem 1: Web Scraping
- Problem 2: Data Cleaning
- Problem 3: Pricing & Discount Analysis

---

## Project Structure

The repository is organized into separate folders for each problem.

```text
Datahut-Science-Assignment/
│
├── README.md
│
├── Problem 1/
│   ├── scraper.py
│   └── products_raw.csv
│
├── Problem 2/
│   ├── clean.py
│   ├── clean.ipynb
│   ├── products_raw.csv
│   └── products_clean.csv
│
├── Problem 3/
│   ├── analysis.ipynb
│   ├── products_clean.csv
│   ├── pricing_outliers.csv
│   ├── discount_distribution.png
│   ├── subbrand_discount_analysis.png
│   └── mrp_vs_discount.png
│   
│
└── .gitignore
```

---

## Problem 1: Web Scraping

- Used Playwright to scrape Adidas India's men's footwear catalogue.
- Collected all product URLs by iterating through paginated product listing pages.
- Extracted product information from the website's `window.__NEXT_DATA__` object instead of parsing HTML elements.
- Saved the scraped data to `products_raw.csv`.

### Fields Collected

- Product URL
- Product Name
- Brand / Sub-brand
- Sale Price
- MRP / Original Price

---

## Problem 2: Data Cleaning
 
The raw dataset was cleaned using pandas. 

- Removed duplicate product URLs (But there is no duplicated).
- Created `discount_amount` and `discount_pct` columns.
- Checked for missing values.
- Validated that Sale Price was never greater than MRP.
- Saved the cleaned dataset as `products_clean.csv`.

---

## Problem 3: Pricing & Discount Analysis

The cleaned dataset was analysed to understand Adidas' pricing and discount strategy.

The analysis included:

- Catalogue and discount overview
- Sub-brand discount comparison
- Price tier analysis
- Relationship (correlation) between MRP and discount percentage
- Pricing outlier detection using the IQR method
- Data visualisations

---

## Static vs Dynamic Website

The Adidas India website uses the Next.js framework. I first inspected the page source and browser developer tools to understand how the product information was loaded. Although the product data was available in the `window.__NEXT_DATA__` object, the product listing pages required JavaScript execution for pagination and loading content. Therefore, I used Playwright to automate the browser and scrape the required data.

---

## Challenges Faced

During the project, I faced the following challenges:

- **Pagination:** The products were spread across multiple pages, so pagination was implemented to collect all product URLs.
- **Cookie Popup:** A cookie consent popup appeared when opening the website. This was handled automatically before scraping.
- **Dynamic Content:** The website used the Next.js framework, so product details were extracted from the `window.__NEXT_DATA__` object using Playwright.
- **Error Handling:** Retry logic was implemented to handle temporary loading failures and failed URLs were recorded for later review.

---

## Statistical Approach

The following statistical methods were used during the analysis:

- **Percentages:** Used instead of raw counts because percentages make it easier to compare categories regardless of the total number of products.
- **Median:** Used to represent the typical discount because discount values were concentrated at common numbers (30%, 40% and 50%), making the median more representative than the mean.
- **Correlation:** Used to measure the relationship between MRP and discount percentage.
- **IQR Method:** Used to identify pricing outliers because it is a method that is less affected by extreme values. Products were first compared across the entire catalogue and then within each sub-brand to identify more meaningful outliers.

---

## Key Findings

- Around **85%** of the products were available at a discounted price.
- **50%** was the most common discount offered.
- **TERREX** had the highest share of discounted products, while **Originals** received comparatively smaller discounts.
- The relationship between MRP and discount percentage was weakly negative (**-0.25**), suggesting that higher-priced products tend to receive slightly smaller discounts.
- Applying the IQR method within each sub-brand identified **63 pricing outliers**.

---

## Assumptions

- The scraped data represents the Adidas India men's footwear catalogue at the time of data collection.
- Discount percentage was calculated using the listed MRP and Sale Price.
- Products were compared within the same sub-brand for outlier detection because they represent similar product groups.

---

## Limitations

- The analysis is based on a single snapshot of the website, so prices and discounts may change over time.
- Only men's footwear products were included in this analysis.
- Factors such as stock availability, seasonal offers, customer demand were not available and therefore were not considered.

---

## Libraries Used

- Playwright
- pandas
- matplotlib
- NumPy

---

## How to Run

1. Run `scraper.py` to scrape the product data and generate `products_raw.csv`.
2. Run `clean.py` to clean the dataset and generate `products_clean.csv`.
3. Open and run `analysis.ipynb` to perform the pricing and discount analysis and generate the visualizations.

---

## Conclusion

This project demonstrates the complete workflow of a data analytics task, including web scraping, data cleaning, exploratory data analysis, visualization and business interpretation.
