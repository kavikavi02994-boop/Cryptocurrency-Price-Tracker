from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd

driver = webdriver.Chrome()

driver.get("https://coinmarketcap.com/")
time.sleep(10)

rows = driver.find_elements(By.XPATH, "//tbody/tr")

data = []

for row in rows[:10]:
    print(row.text)
    data.append(row.text)

df = pd.DataFrame(data, columns=["Crypto Data"])

df.to_csv("crypto_data.csv", index=False)

print("CSV File Saved Successfully")

driver.quit()