from selenium.webdriver.common.by import By
import time
from config import LOGIN, PASSWORD
from app.database import new_task


def kwork_login(driver):
    driver.get('https://kwork.ru/')

    login_button = driver.find_element(By.CLASS_NAME, 'login-js')
    login_button.click()

    time.sleep(5)

    login_field = driver.find_element(By.CSS_SELECTOR, 'input[placeholder="Электронная почта или логин"]')
    login_field.send_keys(LOGIN)
    password_field = driver.find_element(By.CSS_SELECTOR, 'input[placeholder="Пароль"]')
    password_field.send_keys(PASSWORD)

    enter_button = driver.find_element(By.CSS_SELECTOR, '[action="/login"] button' )
    enter_button.click()

    time.sleep(5)


def kwork_parser(driver):
     new_orders = []
     page_number = 1
     while True:
          driver.get(f'https://kwork.ru/projects?a=1&page={page_number}')
          time.sleep(3)
          current_page_element = driver.find_elements(By.CSS_SELECTOR, '.pagination__items .active')
          if current_page_element:
               current_page = int(current_page_element[0].text)
               if current_page != page_number:
                    break
          tasks = driver.find_elements(By.CSS_SELECTOR, '.want-card')
          if not tasks:
               break
          for task in tasks:
               task_name = task.find_element(By.CSS_SELECTOR, '.wants-card__header-title a').text
               show_more = task.find_elements(By.CSS_SELECTOR, '.kw-link-dashed')
               if show_more:
                    show_more[0].click()
                    time.sleep(2)
               full_text_blocks = task.find_elements(By.CSS_SELECTOR, '.wants-card__description-text .breakwords:not([style*="display: none"]) .d-inline')
               if full_text_blocks:
                    task_text = full_text_blocks[0].text
               else:
                    desc_elements = task.find_elements(By.CSS_SELECTOR, '.wants-card__description-text .d-inline')
                    task_text = desc_elements[0].text if desc_elements else 'Описание отсутсвует'
               desired_budget = task.find_element(By.CSS_SELECTOR, '.wants-card__price .d-inline').text
               max_budget_elements = task.find_elements(By.CSS_SELECTOR, '.wants-card__description-higher-price .d-inline')
               max_budget = max_budget_elements[0].text if max_budget_elements else 'Не указан'
               link = task.find_element(By.CSS_SELECTOR, '.wants-card__header-title a').get_attribute('href')
               site_name = 'Kwork'
               is_new = new_task(task_name, task_text, desired_budget, max_budget, link, site_name)
               if is_new:
                    new_orders.append({
                         'task_name': task_name,
                         'task_text': task_text,
                         'desired_budget': desired_budget,
                         'max_budget': max_budget,
                         'link': link,
                         'site_name': site_name
                    })
          page_number += 1
     return new_orders


def fl_parser(driver, main_category, categories):
     new_orders = []
     for category in categories:
          driver.get(f'https://www.fl.ru/projects/category/{main_category}/{category}/')
          time.sleep(3)
          tasks = driver.find_elements(By.CSS_SELECTOR, '.b-page__lenta_item')
          orders = []
          for task in tasks:
               task_name = task.find_element(By.CSS_SELECTOR, '.b-post__grid h2 a').text
               desired_budget = task.find_element(By.CSS_SELECTOR, '.b-post__grid .text-4').text
               max_budget = '-'
               link = task.find_element(By.CSS_SELECTOR, '.b-post__grid h2 a').get_attribute('href')
               if not link.startswith('http'):
                    link = 'https://www.fl.ru' + link
               site_name = 'Fl'
               orders.append({'task_name': task_name,
                              'task_text': None,
                              'desired_budget': desired_budget,
                              'link': link,
                              'max_budget': max_budget,
                              'site_name': site_name})
                    
          for order in orders:
               driver.get(order['link'])
               time.sleep(2)
               order['task_text'] = driver.find_element(By.CSS_SELECTOR, '.fl-project-content__description-text').text
               is_new = new_task(order['task_name'], order['task_text'], order['desired_budget'],
                                 order['max_budget'], order['link'], order['site_name'])
               if is_new:
                    new_orders.append(order)
     return new_orders
