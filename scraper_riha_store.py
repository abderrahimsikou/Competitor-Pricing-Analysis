from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import re

# ---------------- Browser Settings ----------------
options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
)

driver = webdriver.Chrome(options=options)

# ---------------- URL ----------------
url = "https://riha.ma/product-category/parfum-femme/eau-de-parfum-femme/"
driver.get(url)

WebDriverWait(driver, 20).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.product-item"))
)

products = driver.find_elements(By.CSS_SELECTOR, "div.product-item")

data = []

# ---------------- SCRAPING ----------------
for p in products:

    # -------- PRODUCT NAME --------
    try:
        name = p.find_element(
            By.CSS_SELECTOR,
            "a.woocommerce-loop-product__title"
        ).text.strip()
    except:
        name = None

    # -------- CURRENT PRICE --------
    try:
        price = p.find_element(
            By.CSS_SELECTOR,
            "span.price ins span.woocommerce-Price-amount"
        ).text.strip()
    except:
        try:
            price = p.find_element(
                By.CSS_SELECTOR,
                "span.price span.woocommerce-Price-amount"
            ).text.strip()
        except:
            price = None

    # -------- OLD PRICE (REAL ONLY) --------
    old_price = None

    # Case 1: real <del>
    try:
        old_price = p.find_element(
            By.CSS_SELECTOR,
            "span.price del span.woocommerce-Price-amount"
        ).text.strip()
    except:
        pass

    # Case 2: accessibility text (still real)
    if not old_price:
        try:
            sr = p.find_element(
                By.CSS_SELECTOR,
                "span.price span.screen-reader-text"
            ).text
            match = re.search(r"(\d+\s*MAD)", sr)
            if match:
                old_price = match.group(1)
        except:
            pass

    # -------- DISCOUNT LABEL --------
    try:
        discount = p.find_element(
            By.CSS_SELECTOR,
            "span.badge.sale-label"
        ).text.strip()
    except:
        try:
            discount = p.find_element(
                By.CSS_SELECTOR,
                "span.badge.deal-label"
            ).text.strip()
        except:
            discount = None

    data.append({
        "product_name": name,
        "price": price,
        "old_price": old_price,
        "discount": discount,
    })

# ---------------- SAVE ----------------
df = pd.DataFrame(data)
df.to_csv("riha_eau_de_parfum.csv", index=False, encoding="utf-8-sig")

driver.quit()

print("✅ Done! File saved: riha_eau_de_parfum.csv")
