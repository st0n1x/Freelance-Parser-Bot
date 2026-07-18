import os
from dotenv import load_dotenv
load_dotenv()


TOKEN = os.getenv('BOT_TOKEN')
PASSWORD = os.getenv('PASSWORD')
LOGIN = os.getenv('LOGIN')

PROGRAMMING_LIST =['python', 'sozdanie-skriptov', 'parsing-dannyih',
                'razrabotka-programm-na-zakaz', 'integraciya-po-api',
                'razrabotka-chat-botov']
AUTO_BUSINESS_LIST = ['boty-dlya-biznesa', 'ai-avtomatizatsiya',
                    'avtomatizacziya-rassylok', 'biznes-analitika']