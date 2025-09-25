import pytest
from selenium import webdriver 
from selenium.webdriver.common.by import By 
import time
from selenium.webdriver.support.ui import Select

URL = "C:\\Users\\Aluno\\Downloads\\ExProva_Selenium-master\\ExProva_Selenium-master\\index.html"

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(URL)
    yield driver
    driver.quit()

def test_login_valido(driver):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(3)
    driver.find_element(By.ID, "nome").send_keys("admin")
    time.sleep(1)
    driver.find_element(By.ID, "email").send_keys("kamily@email")
    time.sleep(1)
 
def test_dropdown(driver):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(3)
    select = Select(driver.find_element(By.ID, "assunto"))
    time.sleep(1)
    select.select_by_visible_text("Dúvidas")
    time.sleep(1)
    assert select.first_selected_option.text=="Dúvidas"
    select.select_by_visible_text("Suporte")
    time.sleep(1)
    assert select.first_selected_option.text=="Suporte"
    select.select_by_visible_text("Sugestões")
    time.sleep(1)
    assert select.first_selected_option.text=="Sugestões"

def test_mensagem_valido(driver):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(3)
    driver.find_element(By.ID, "mensagem").send_keys("bom trabalho")
    time.sleep(1)

def test_botao_valido(driver):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(3)
    driver.find_element(By.ID, "nome").send_keys("admin")
    time.sleep(1)
    driver.find_element(By.ID, "email").send_keys("kamily@email")
    time.sleep(1)
    select = Select(driver.find_element(By.ID, "assunto"))
    time.sleep(1)
    select.select_by_visible_text("Dúvidas")
    time.sleep(1)
    driver.find_element(By.ID, "mensagem").send_keys("bom trabalho")
    time.sleep(1)
    driver.find_element(By.ID, "btn-envio").click()
    time.sleep(1)
    texto = driver.find_element(By.ID, "mensagem-clique").text
    assert texto == "Informações enviadas com sucesso!"
   
