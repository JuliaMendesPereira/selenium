from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

options = Options()
options.headless = False  


navegador = webdriver.Chrome(options=options)


navegador.get("https://www.google.com")

time.sleep(5)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
import time


options = Options()
options.headless = False  


navegador = webdriver.Chrome(options=options)


navegador.get("https://www.youtube.com")


time.sleep(3)


campo_busca = navegador.find_element(By.NAME, "search_query")


tema = "Lo-fi music"
campo_busca.send_keys(tema)
campo_busca.send_keys(Keys.ENTER)


time.sleep(4)


titulos = navegador.find_elements(By.ID, "video-title")


print(f"\n🎧 Resultados para: {tema}\n")
for i in range(5):
    print(f"{i+1}. {titulos[i].text}")


navegador.quit()
