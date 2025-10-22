import requests
from bs4 import BeautifulSoup
import json

# Чтение исходных данных из файла
with open('output1.json', 'r', encoding='utf-8') as f:
    json_data = json.load(f)

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
                  ' Chrome/58.0.3029.110 Safari/537.3'
}

# Создаём список для результатов
results = []

for item in json_data:
    url = item['Ссылка']
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        content_div = soup.find('div', class_='document-page__content document-page_left-padding')

        content_text = ''
        if content_div:
            content_text = content_div.get_text(strip=True)
        else:
            content_text = 'Контент не найден'

        # добавляем полученные данные к исходным
        item['content'] = content_text
        results.append(item)

    except requests.RequestException as e:
        print(f"Ошибка при скачивании {url}: {e}")
        # Можно добавить в результат с пометкой об ошибке
        item['content'] = f'Ошибка: {e}'
        results.append(item)

# Записываем результат в новый файл
with open('text.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=4)

print("Обработка завершена. Результаты сохранены в result.json.")