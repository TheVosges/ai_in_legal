from selenium import webdriver
import byerecaptcha

def solveCaptha(url):
    options = webdriver.ChromeOptions()
    options.add_argument('--lang=en-US') #need for recaptcha be in english
    driver = webdriver.Chrome()
    driver.get(url)
    print(byerecaptcha.byerecaptcha.predict()) #FOR PREDICTION ON YOUR PC
    driver.close()
    driver.quit()

solveCaptha("https://www.sejm.gov.pl/sejm7.nsf/druk.xsp?nr=3985")