import requests
import os
from pathlib import Path


class APIRequester:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, url):
        try:
            full_url = f'{self.base_url}{url}'
            response = requests.get(full_url)
            response.raise_for_status()  # Проверка на ошибки статуса
            return response
        except requests.RequestException:
            print('Возникла ошибка при выполнении запроса')


class SWRequester(APIRequester):

    def get_sw_categories(self):
        url = '/'
        try:
            response = self.get(url)
            response.raise_for_status()  # Проверка на ошибки статуса
            data = response.json()  # Получаем ответ в формате dict
            list_of_categories = data.keys()  # Ключи ['people', 'planets', 'films', 'species', 'vehicles', 'starships']
            return list_of_categories  # Возвращаем ключи ['people', 'planets', 'films', 'species', 'vehicles', 'starships']
        except requests.RequestException:
            print('Возникла ошибка при выполнении запроса')

    def get_sw_info(self, sw_type):
        url = f'/{sw_type}/'
        try:
            response = self.get(url)
            response.raise_for_status()  # Проверка на ошибки статуса
            data = response.text
            return data
        except requests.RequestException:
            print('Возникла ошибка при выполнении запроса')


def save_sw_data():
    base_url = 'https://swapi.dev/api'
    file_path = ''
    data_dir = Path('data')
    root_dir = 'data'
    # Создаем папку data
    try:
        data_dir.mkdir(exist_ok=True)
    except OSError as e:
        print(f'Ошибка при создании директории {data_dir}: {e}')
        return  # Если не удалось создать директорию, выходим и код дальше не выполняем, так как нет корневой папки
    # Создаем объект класса и получаем список категорий
    SWRequest_obj = SWRequester(base_url)
    response_categories = SWRequest_obj.get_sw_categories()  # Это список ['people', 'planets', 'films', 'species', 'vehicles', 'starships']
    # Перебираем список категорий, формируем файлы и записываем туда информацию по категории
    for category in response_categories:
        information_category = SWRequest_obj.get_sw_info(category)  # Получаем информацию по каждой категории
        file_path = f'{root_dir}/{category}.txt'  # Формируем путь файла
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(str(information_category))


save_sw_data()
