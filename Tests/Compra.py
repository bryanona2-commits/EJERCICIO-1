import time
import unittest

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.service import Service
#Este lineas de codigo sirven para realizar un debug en caso que estemos trabajando con arquitectura POM
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
#
from Pages.Funcion import FuncionesGlobales


class Soporte(unittest.TestCase):

   def setUp(self):
        service = Service(r"C:\WebDriver\chromedriver.exe")
        self.driver = webdriver.Chrome(service=service)
        
   
   def test_Soporte(self):
         driver = self.driver
         funciones = FuncionesGlobales(driver)
         funciones.Navegar("https://www.demoblaze.com/",3)
         funciones.Click_Mixto("xpath", "//div[@id='tbodyid']//div[1]//div[1]//a[1]//img[1]", 5)
         funciones.Click_Mixto("xpath", "//a[text()='Add to cart']", 5)
         funciones.Aceptar_Alerta()
         funciones.Click_Mixto("xpath", "//li[@class='nav-item active']//a[@class='nav-link']", 5)
         funciones.Click_Mixto("xpath", "//div[@class='col-lg-9']//div[2]//div[1]//a[1]//img[1]", 5)
         funciones.Click_Mixto("xpath", "//a[normalize-space()='Add to cart']", 5)
         funciones.Aceptar_Alerta()
         funciones.Click_Mixto("xpath", "//a[normalize-space()='Cart']", 5)
         funciones.Click_Mixto("xpath", "//button[normalize-space()='Place Order']", 5)
         funciones.Texto_Mixto("id","name","Bryan ", 5)
         funciones.Texto_Mixto("id","country","Ecuador", 5)
         funciones.Texto_Mixto("id","city","Quito", 5)
         funciones.Texto_Mixto("id","card","2225147000250152", 5)
         funciones.Texto_Mixto("id","month","03/29", 5)
         funciones.Texto_Mixto("id","year","2026", 5)
         funciones.Click_Mixto("xpath", "//button[normalize-space()='Purchase']",  5)

if __name__ == '__main__':
    unittest.main()
