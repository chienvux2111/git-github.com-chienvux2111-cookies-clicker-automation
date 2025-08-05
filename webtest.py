import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = uc.Chrome()
try:
    driver.get('https://orteil.dashnet.org/cookieclicker/')


    change_language = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'English')]"))
    )
    change_language.click()

    cookie_id = "bigCookie"
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.ID, cookie_id))
    )

    cookie = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "bigCookie"))
    )
    product_name_prefix = "productName"
    product_price_prefix = "productPrice"
    product_prefix = "product"
    while True:
        try:
            cookie.click()
            cookie_count = driver.find_element(By.ID, "cookies").text.split(" ")[0]
            cookie_count = int(cookie_count.replace(",",""))
            print(cookie_count)
            time.sleep(0.1)  # nhỏ delay để dễ nhìn, tránh CPU 100%
        except Exception as e:
                print("Error:", e)
                continue

        for i in range(4):
            product_name = driver.find_element(By.ID,product_name_prefix + str(i)).text.replace(",", "")
            product_price = driver.find_element(By.ID,product_price_prefix + str(i)).text.replace(",", "")
            if not product_price.isdigit():
                continue


            product_price = int(product_price)
            if cookie_count >= product_price:
                product = driver.find_element(By.ID, product_prefix + str(i))
                product.click()
                break
            
finally:
    driver.quit()