import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains


options = Options()
options.add_argument('--headless=new')
options.add_argument('--no-sandbox')
options.add_argument('disable-dev-shm-usage')
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36")

url = "https://www.startech.com.bd/product/search?search=play%20Station%205"
driver = webdriver.Chrome(options=options)
driver.get(url)
driver.maximize_window()

try :
    time.sleep(2)
    product_list = []
    products = driver.find_elements(By.CSS_SELECTOR, "div.p-item-inner")
    if products :
        for product in products :
            clickable = product.find_element(By.CSS_SELECTOR, "div.p-item-details>h4.p-item-name>a").get_attribute("href")
            if clickable :
                product_list.append(clickable)
                time.sleep(3)
            else :
                print("Heading not found")
        i = 0
        product_data = []
        while i < len(product_list):
            driver.get(product_list[i])
            # print(product_list[i])
            try : 
                main_img = driver.find_element(By.CLASS_NAME, "main-img").get_attribute('src')
                product_name = driver.find_element(By.CLASS_NAME, "product-name").text
                product_status = driver.find_element(By.CLASS_NAME, "product-status").text
                discount_price = driver.find_element(By.CSS_SELECTOR, "td.product-price>ins").text
                regular_price = driver.find_element(By.CSS_SELECTOR, "td.product-regular-price").text
                # print(main_img)
            except :
                print("Error occured")
            product_data.append({
                'id': i,
                'image': main_img,
                'title': product_name,
                'status': product_status,
                'discount price': discount_price,
                'regular price': regular_price,
            },
            )
            i += 1
        # print(product_list)
        with open("star_tech.json","w", encoding="utf-8") as f :
            json.dump(product_data, f, ensure_ascii=False, indent=2)
        
    else :
        print("Product not available")
except :
    print("Error found")
