#  Импортируем необходимые библиотеки и модули
from datetime import datetime, timedelta
import time
from trio import current_time
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import pyautogui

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

#  Создаём экземпляр класса ActionChains для перемещения по окну браузера
action = ActionChains(driver)


#  Находим поле для ввода даты
date_input = driver.find_element(By.XPATH, "//input[@id='datePickerMonthYearInput']")

#  Проверяем, что находится в поле ввода даты
#  value_entered_date = "данные отсутствуют"
value_entered_date = date_input.get_attribute("value")
print(f"Элемент с полем ввода содержит значение: '{value_entered_date}'")
time.sleep(3)

#  Очищаем поле для ввода даты
date_input.send_keys(Keys.CONTROL + "a")
date_input.send_keys(Keys.DELETE)
print('Очищаем поле ввода')
time.sleep(3)

#  Проверяем, что находится в поле ввода даты
value_entered_date = date_input.get_attribute("value")
print(f"Элемент с полем ввода содержит значение: '{value_entered_date}'")
time.sleep(3)

#  Получим текущую дату
current_date = datetime.now()

#  Вычислим дату, которая больше чем current_date на 10 дней
plus_10_date = current_date + timedelta(days=10)

#  Преобразуем эту дату в строку нужного формата "%m/%d/%Y"
#  В обучающем видео другой формат (перепутаны месяц и дата, другой разделитель),
#  и ввод в поле приводит к ошибке, которая неочевидна(?)
date_to_input = plus_10_date.strftime("%m/%d/%Y")

#  Вводим вычисленную дату в поле для ввода даты
date_input.send_keys(date_to_input)
print(f"Помещаем в поле значение '{date_to_input}'")  #  Визуальный контроль того, что мы вводим в поле даты
time.sleep(3)

#  Проверяем, что находится в поле ввода даты
value_entered_date = "данные отсутствуют"
value_entered_date = date_input.get_attribute("value")
print(f"Элемент с полем ввода содержит значение: '{value_entered_date}'")
time.sleep(3)

#  Жмём клавишу ENTER (так иногда делают для завершения редактирования/ввода))))
pyautogui.press('enter')
print('Жмём ENTER')
time.sleep(3)

#  Проверяем, что находится в поле ввода даты
value_entered_date = "данные отсутствуют"
value_entered_date = date_input.get_attribute("value")
print(f"Элемент с полем ввода содержит значение: '{value_entered_date}'")
time.sleep(3)

#  Проверяем, находится ли в поле ввода даты ожидаемая дата
assert date_input.get_attribute("value") == date_to_input, 'Дата в поле должна совпадать в ранее введённой'
print('Введённая дата корректна')

# time.sleep(3)
# #  Закрываем браузер
# driver.close()



