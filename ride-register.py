from selenium import webdriver, types
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager

import time
import logging
import sys, getopt

def checkIfRideMatch(rideToCheck, location, rideTime) :
   print(rideToCheck.id)
   rideTitle = rideToCheck.find_element(By.XPATH, ".//h3")
   rideDescription = rideToCheck.find_element(By.XPATH, ".//p")
   if location in rideTitle.text:
      if rideTime in rideDescription.text:
         return True
   return False
def tryFindMatchRide(driver, location, rideTime):
   rideOptions = driver.find_elements(By.XPATH, "//div[@id='report_15397761536976968_catch']//a[.//p]")
   transport = next(filter(lambda lol : checkIfRideMatch(lol,location,rideTime), rideOptions), None)
   return transport
def tryMoveToNextPage(driver):
   try: 
         nextBtn = driver.find_element(By.XPATH, "//a[contains(text(),'הבא')]")
         nextBtn.click()
         time.sleep(1)
         return True
   except NoSuchElementException:
      return False
def setupLogging():
   logging.basicConfig(
      level=logging.INFO,
      filename="logs.txt",
      filemode='a',
      format='%(asctime)s,%(msecs)d %(name)s [%(levelname)s] %(message)s',
      datefmt='%H:%M:%S',
      encoding="UTF-8"
      )
def registerToRide(registerDate, location,phone, rideTime):
   isRegisterSuccess = False;
   while isRegisterSuccess != True :
      try: 
         logging.info("starting new cycle...")
         options = Options()
         options.add_experimental_option("detach", True)
         # options.add_argument("--headless")
         driver = None
         driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
         driver.get("https://g21be6a55731971-transportation.adb.il-jerusalem-1.oraclecloudapps.com/ords/r/82_trans/rides/")
         
         phoneInput = driver.find_element(By.XPATH, "//input[@id='P9998_MOBILE_NUM']")
         loginButton = driver.find_element(By.XPATH, "//button[@id='B15397675230976967']")
         phoneInput.send_keys(phone)
         loginButton.click()
         time.sleep(1)
         registerButton = driver.find_element(By.XPATH, "//button[@id='B15397069171976961']")
         registerButton.click()
         time.sleep(1)
         dateSelector = driver.find_element(By.XPATH, "//input[@id='P2_DATE_input']")
         for char in range(len(dateSelector.get_attribute("value"))) :
            dateSelector.send_keys(Keys.BACK_SPACE)
         time.sleep(1)
         dateSelector.send_keys(registerDate)
         time.sleep(1)
         dateSelector.send_keys(Keys.ENTER)
         time.sleep(1)
         rideOptions = driver.find_elements(By.XPATH, "//div[@id='report_15397761536976968_catch']//a[.//p]")

         transport = tryFindMatchRide(driver, location, rideTime)
         while transport is None and tryMoveToNextPage(driver):
            transport = tryFindMatchRide(driver, location, rideTime)
         if transport is None:      
            logging.info("no transport open yet for the given values :(")
            logging.info("going to sleep")
            # driver.close()
            # time.sleep(30)
            continue   
         transport.click()
         time.sleep(1)
         submitBtn = driver.find_element(By.XPATH, "//button[@id='B15399106140976982']")
         submitBtn.click()
         # driver.close()
         logging.info("register successfully, enjoy your ride :)")
         isRegisterSuccess = True
      except: 
         logging.error("Something went wrong :(")
      finally:
         if driver is not None: 
            driver.close()
         time.sleep(30)

def main(argv):
   setupLogging()

   registerDate = None
   location = None
   rideTime = None
   phone = None
   
   # registerDate = "04/12/2023"
   # location = "מעוף - מפקדה"
   # rideTime = "13:00"
   # phone = "0528191855"

   try:
      opts, args = getopt.getopt(argv,"hd:l:p:t:",["registerDate=","rideLocation=","phone=","rideTime="])
   except:
      print ('ride-register.py -d <registerDate> -l <rideLocation> -p <phone> -t <rideTime> ')
      sys.exit(2)
   for opt, arg in opts:
      if opt == '-h':
         print ('ride-register.py -d <registerDate> -l <rideLocation> -p <phone> -t <rideTime> ')
         sys.exit()
      elif opt in ("-d", "--registerDate"):
         registerDate = arg
      elif opt in ("-l", "--rideLocation"):
         location = arg
      elif opt in ("-p", "--phone"):
         phone = arg
      elif opt in ("-t", "--rideTime"):
         rideTime = arg
   if None in [registerDate, location, rideTime, phone]:
      print ('ride-register.py -d <registerDate> -l <rideLocation> -p <phone> -t <rideTime> ')
      sys.exit(2)
   logging.info('The registerDate is: ' + registerDate)
   logging.info('The location is: ' + location)
   logging.info('The phone is: ' + phone)
   logging.info('The rideTime is: ' + rideTime)
   logging.info(rideTime)
   
   registerToRide(registerDate, location, phone, rideTime )

if __name__ == "__main__":
   main(sys.argv[1:])
else: 
   sys.exit(2)
   
