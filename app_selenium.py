import streamlit as st
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import urllib.parse
from selenium.webdriver.common.action_chains import ActionChains
import time

# ---------- Function to open Selenium Chrome ----------
def create_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # run in background
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# ---------- Search and get first Amazon product ----------
def search_amazon(product_name):
    driver = create_driver()
    query = urllib.parse.quote_plus(product_name)
    url = f"https://www.amazon.in/s?k={query}"
    driver.get(url)
    time.sleep(3)  # wait for page to load
    try:
        result = driver.find_element(By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
        title = result.find_element(By.TAG_NAME, "h2").text
        price = result.find_element(By.CSS_SELECTOR, "span.a-price-whole").text
        link = result.find_element(By.TAG_NAME, "a").get_attribute("href")
    except:
        title, price, link = "N/A", "N/A", url
    driver.quit()
    return {"site": "Amazon", "title": title, "price": price, "url": link}

def search_flipkart(product_name):
    driver = create_driver()
    query = urllib.parse.quote_plus(product_name)
    url = f"https://www.flipkart.com/search?q={query}"
    driver.get(url)
    time.sleep(3)

    # Close login popup if present
    try:
        close_button = driver.find_element(By.CSS_SELECTOR, "button._2KpZ6l._2doB4z")
        close_button.click()
        time.sleep(1)
    except:
        pass  # popup not present

    # Now find first product with title & price
    try:
        results = driver.find_elements(By.CSS_SELECTOR, "div._1AtVbE")
        for result in results:
            try:
                title_elem = result.find_element(By.CSS_SELECTOR, "div.B_NuCI")
                price_elem = result.find_element(By.CSS_SELECTOR, "div._30jeq3._16Jk6d")
                title = title_elem.text
                price = price_elem.text
                link = result.find_element(By.TAG_NAME, "a").get_attribute("href")
                driver.quit()
                return {"site": "Flipkart", "title": title, "price": price, "url": link}
            except:
                continue
        driver.quit()
        return {"site": "Flipkart", "title": "N/A", "price": "N/A", "url": url}
    except:
        driver.quit()
        return {"site": "Flipkart", "title": "N/A", "price": "N/A", "url": url}


# ---------- Streamlit UI ----------
st.title("🛒 Smart Price Comparison Tool")
st.write("Enter a product name, and it will fetch prices from Amazon and Flipkart automatically.")

product_name = st.text_input("Enter Product Name")

if st.button("Search and Compare"):
    if product_name:
        amazon_data = search_amazon(product_name)
        flipkart_data = search_flipkart(product_name)

        results = [amazon_data, flipkart_data]

        # Display results
        for r in results:
            st.write(f"**{r['site']}**: {r['title']}")
            st.write(f"Price: {r['price']}")
            st.write(f"[Buy here]({r['url']})")
            st.write("---")

        # Compare prices
        try:
            cheapest = min(
                [r for r in results if r["price"] != "N/A"],
                key=lambda x: int("".join(filter(str.isdigit, x["price"])))
            )
            st.success(f"🔥 Cheapest Price: {cheapest['price']} on {cheapest['site']}")
        except:
            st.error("Could not compare prices. Some price data is missing.")
    else:
        st.warning("Please enter a product name.")
