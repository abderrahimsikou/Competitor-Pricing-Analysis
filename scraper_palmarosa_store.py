from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
import re

# ---------------- Browser Settings ----------------
options = Options()
options.add_argument('--headless')  # Run Browser In The background
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')


driver = webdriver.Chrome(options=options)

# ---------------- URL ----------------
url = "https://palmarosashop.com/parfum/parfum-femme/eau-de-parfum-femme.html"
driver.get(url)

# ---------------- Wait for products ----------------
WebDriverWait(driver, 20).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.product"))
)

products = driver.find_elements(By.CSS_SELECTOR, "li.product")

data = []


# ---------------- Scraping ----------------
for p in products:
    try:
        name = p.find_element(By.CSS_SELECTOR, "strong.product-item-name").text.strip()
    except:
        name = None

    try:
        price = p.find_element(By.CSS_SELECTOR, "span.price").text
    except:
        price = None

    try:
        old_price = p.find_element(By.CSS_SELECTOR, "span.old-price").text
    except:
        old_price = None

    try:
        discount = p.find_element(By.CSS_SELECTOR, "span.discount-percent").text
    except:
        discount = None

    data.append({
        "product_name": name,
        "price": price,
        "old_price": old_price,
        "discount": discount
    })

# ---------------- Save CSV ----------------
df = pd.DataFrame(data)
df.to_csv("palmarosa_eau_de_parfum.csv", index=False, encoding="utf-8-sig")

driver.quit()

print("✅ Done! File saved: palmarosa_eau_de_parfum.csv")



