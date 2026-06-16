#  Импортируем необходимые библиотеки и модули
from datetime import datetime, timedelta
import time
#  from trio import current_time
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
#  from selenium.webdriver.common.action_chains import ActionChains
#  import pyautogui

#  Chrome. Создаём переменную для опций браузера
options = webdriver. ChromeOptions()
options.add_experimental_option("detach", True)
#options.add_argument ("--headless")
driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=options
)
base_url = 'https://demoqa.com/date-picker'
driver.get(base_url)
driver.set_window_size(920, 1080)
time.sleep(1)
print('_'*20)

#  Находим и очищаем поле для ввода даты
date_input = driver.find_element(By.XPATH, "//input[@id='datePickerMonthYearInput']")
date_input.send_keys(Keys.CONTROL + "a")
date_input.send_keys(Keys.DELETE)
print('Очищаем поле ввода')
time.sleep(2)

#  Вычислим дату, которая больше текущей даты на 10 дней, преобразуем эту дату в строку нужного формата "%m/%d/%Y"
plus_10_date = datetime.now() + timedelta(days=10)
date_to_input = plus_10_date.strftime("%m/%d/%Y")

#  Вводим вычисленную дату в поле для ввода даты
date_input.send_keys(date_to_input)
print(f"Помещаем в поле значение '{date_to_input}'")  #  Визуальный контроль того, что именно мы вводим в поле даты

#  Жмём клавишу ENTER (так иногда делают для завершения редактирования/ввода))))
date_input.send_keys(Keys.ENTER)
print('Жмём ENTER')
time.sleep(2)

#  Проверяем, находится ли в поле ввода даты ожидаемая дата
assert date_input.get_attribute("value") == date_to_input, 'Дата в поле должна совпадать в ранее введённой'
print('Введённая дата корректна')

time.sleep(3)
#  Закрываем браузер
driver.close()



