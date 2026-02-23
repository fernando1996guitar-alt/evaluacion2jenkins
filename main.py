from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def esperar(driver, condicion, timeout=10):
    return WebDriverWait(driver, timeout).until(condicion)


service = Service("msedgedriver.exe")
driver = webdriver.Edge(service=service)
driver.maximize_window()

driver.get("https://webdriveruniversity.com/")

main_window = driver.current_window_handle


ajax_loader = esperar(
    driver,
    EC.element_to_be_clickable((By.XPATH, "//h1[text()='AJAX LOADER']/parent::div"))
)

ajax_loader.click()

esperar(driver, EC.number_of_windows_to_be(2))

for window in driver.window_handles:
    if window != main_window:
        driver.switch_to.window(window)
        break

inicio = time.time()

esperar(
    driver,
    EC.invisibility_of_element_located((By.ID, "loader"))
)

fin = time.time()
tiempo_carga = fin - inicio

print(f"Tiempo de carga del Ajax Loader: {tiempo_carga:.2f} segundos")

boton = esperar(
    driver,
    EC.element_to_be_clickable((By.ID, "button1"))
)

boton.click()

modal = esperar(
    driver,
    EC.visibility_of_element_located((By.CLASS_NAME, "modal-content"))
)

if modal.is_displayed():
    print("Modal mostrado correctamente")
else:
    print("Modal no apareció")

driver.quit()