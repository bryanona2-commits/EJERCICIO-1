import time
import unittest

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains



class FuncionesGlobales():

    def __init__(self,driver):
        self.driver=driver
    
    def Tiempo(self,tie):
        t=time.sleep(tie)
        return t

    def SEX(self,elemento):
        val = WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.XPATH, elemento)))
        # {block:'center'}  -> Sirve para que el elemento quede al centro.
        val = self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", val)
        val = self.driver.find_element(By.XPATH, elemento)
        return val

    def SEI(self,elemento):
        val = WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.ID, elemento)))
        val = self.driver.execute_script("arguments[0].scrollIntoView();", val)
        val = self.driver.find_element(By.ID, elemento)
        return val


    #Funcion para navegar 
    def Navegar(self, Url,Tiempo):
        self.driver.get(Url)
        self.driver.maximize_window()
        print("Página abierta: "+str(Url))
        t = time.sleep(Tiempo)
        return t


    #Funcion para dar click
    def Click_Mixto(self, tipo, selector,tiempo):
        if (tipo == "xpath"):
            try:
                val=self.SEX(selector)
                val.click()
                print("dando click en {} -> {} ".format(selector, selector))
                t = time.sleep(tiempo)
                return t
            except TimeoutException as ex:
                print(ex.msg)
                print("No se encontro el Elemento" + selector)
                return t
        elif (tipo == "id"):
            try:
                val=self.SEI(selector)
                val.click()
                print("dando click en {} -> {} ".format(selector, selector))
                t = time.sleep(tiempo)
                return t
            except TimeoutException as ex:
                print(ex.msg)
                print("No se encontro el Elemento" + selector)
                return t
            

    #Funcion para texto         
    def Texto_Mixto(self,tipo,selector,texto,tiempo):
        if(tipo=="xpath"):
            try:
                val=self.SEX(selector)
                val.clear()
                val.send_keys(texto)
                print("Escribiendo en el campo {} el texto -> {} ".format(selector,texto))
                t = time.sleep(tiempo)
                return t
            except TimeoutException as ex:
                print(ex.msg)
                print("No se encontro el Elemento" + selector)
                return t
        elif(tipo == "id"):
            try:
                val=self.SEI(selector)
                val.clear()
                val.send_keys(texto)
                print("Escribiendo en el campo {} el texto -> {} ".format(selector, texto))
                t = time.sleep(tiempo)
                return t
            except TimeoutException as ex:
                print(ex.msg)
                print("No se encontro el Elemento " + selector)
                return t


    def Aceptar_Alerta(self):
        alerta = WebDriverWait(self.driver, 10).until(
            EC.alert_is_present()
        )
        alerta.accept()
