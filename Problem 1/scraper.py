
from playwright.sync_api import sync_playwright
import pandas as pd


# ________CONFIGURATION________

BASE_URL = "https://www.adidas.co.in/men-shoes?start={}"


# ________ACCEPT COOKIE POPUP________

def accept_cookies(page):

    try:
        page.get_by_text('ACCEPT TRACKING').click(timeout=5000)
        print('Cookie popup accepted')

    except:
        print('Cookie popup already handled')


# ________COLLECT PRODUCT URLS________

def collect_product_urls(page):

    product_urls = set()
    page_number = 1
    start = 0

    while True:

        url = BASE_URL.format(start)

        print('\n----------------------------------')
        print(f'Opening Page {page_number}')
        print(url)

        page.goto( url, wait_until="domcontentloaded", timeout=60000)

        page.wait_for_timeout(3000)

        if page_number == 1:
            accept_cookies(page)
            page.wait_for_timeout(3000)

        links = page.locator("a[href*='.html']")

        link_count = links.count()

        print(f'Links found: {link_count}')

        before = len(product_urls)

        for i in range(link_count):

            href = links.nth(i).get_attribute("href")

            if (
                href 
                and href.startswith("https://www.adidas.co.in") 
                and href.endswith(".html")):

                product_urls.add(href)

        after = len(product_urls)

        print(f'Unique URLs collected: {after}')

        # stop when there are no product links or no new URLs
        if link_count == 0 or after == before:

           print('\nPagination completed.')

           break

        start += 48
        page_number += 1

    return list(product_urls)


# ________EXTRACT PRODUCT DATA_________

def extract_product_data(page, url):

    for attempt in range(2):   # try maximum 2 times

        try:

            print(f'Scraping: {url}')

            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            
            page.wait_for_timeout(1500)
     
            # extract product information from Next.js page data
            next_data = page.evaluate("() => window.__NEXT_DATA__")

            product_store = (
                next_data["props"]
                         ["pageProps"]
                         ["initialState"]
                         ["productStore"]
                         ["products"])

            product_id = list(product_store.keys())[0]

            data = product_store[product_id]["data"]
            
            pricing = data.get("pricing_information", {})
            attributes = data.get("attribute_list", {})

            product = {
                "Product URL": url,
                "Product Name": data.get("name"),
                "Brand / Sub-brand": attributes.get("brand"),
                "Sale Price": pricing.get("currentPrice"),
                "MRP / Original Price": pricing.get("standard_price")}
            
            print(f"Extracted: {data.get('name')}")

            return product

        except Exception as e:

            print(f'Attempt {attempt+1} failed for:')
            print(url)
            print(e)

            if attempt == 1:

                with open("failed_urls.txt", "a", encoding="utf-8") as f:
                    f.write(url + "\n")

                return None

            page.wait_for_timeout(2000)
            print("Retrying...\n")


# __________MAIN__________

def main():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        urls = collect_product_urls(page)

        page.close()

        print("\n=====================================")
        print("SCRAPING FINISHED")
        print("=====================================")

        print(f'Total Unique Products : {len(urls)}')

        print("\nScraping all products...\n")

        products = []

        product_page = browser.new_page()

        # open first product
        product_page.goto( urls[0], wait_until="domcontentloaded", timeout=60000)

        # accept cookie once
        accept_cookies(product_page)

        # scrape all products
        for i, url in enumerate(urls, start=1):

            product = extract_product_data(product_page, url)

            if product is not None:
                products.append(product)

        product_page.close()

        # final CSV
        df = pd.DataFrame(products)

        df.to_csv('products_raw.csv', index=False)

        print("\n===================================")
        print("CSV Saved Successfully!")
        print("===================================")

        print(df.head())

        browser.close()

if __name__ == "__main__":
    main()
