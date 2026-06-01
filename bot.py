from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# variables
URL = "https://www.mediafire.com/upgrade/registration.php?pid=free"

# spécifier le chemin vers le geckodriver
# service = Service("geckodriver.exe")

# initialiser le webdriver avec le service
driver = webdriver.Firefox()

# récupérer l'url de la page web cible
driver.get(URL)

# rechercher et remplir les champs
first_name = driver.find_element(By.NAME, "reg_first_name")
first_nameValue = "junior"
first_name.send_keys(first_nameValue)

last_name = driver.find_element(By.NAME, "reg_last_name")
last_nameValue = "stephane"
last_name.send_keys(last_nameValue)

email = driver.find_element(By.NAME, "reg_email")
emailValue = "stephaneboska@gmail.com"
email.send_keys(emailValue)

password = driver.find_element(By.NAME, "reg_pass")
passwordValue = "Boska@1234567890"
password.send_keys(passwordValue)

# cliquer sur le bouton de création de compte
create_account = driver.find_element(By.ID, "signup_continue")
create_account.click()

# attendre queleques secondes
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "signup_continue")))
WebDriverWait(driver, 10).until(EC.title_contains("MediaFire"))


# fermer le navigateur
driver.quit()