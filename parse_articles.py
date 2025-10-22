import requests
from bs4 import BeautifulSoup
import json
import re
import uuid  # импортируем модуль для генерации UUID

# Пути к вашим JSON файлам
json_files = ['laws.json', 'codes.json']

# Заготовка для объединения данных из двух файлов
documents = []

# Чтение данных из двух файлов
for json_file in json_files:
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
        documents.extend(data)

base_url = "https://www.consultant.ru/"
result = []

# Регулярное выражение для извлечения номера статьи
pattern = re.compile(r'/document/cons_doc_LAW_(\d+)/')

for doc in documents:
    relative_link = doc.get("Ссылка")
    if not relative_link:
        continue

    # Обработка ссылок
    if relative_link.startswith("//"):  # протокол-относительная ссылка
        url = "https:" + relative_link
    elif relative_link.startswith("/"):  # абсолютная внутри сайта
        url = base_url + relative_link
    elif relative_link.startswith("http"):  # полная ссылка
        url = relative_link
    else:
        # возможный случай относительной ссылки без слэша
        url = base_url + "/" + relative_link

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        toc_div = soup.find('div', class_='document-page__toc')
        if toc_div:
            a_tags = toc_div.find_all('a')
            for a in a_tags:
                title = a.get_text(strip=True)
                href = a.get('href')
                article_number = None
                if href:
                    # Обработка href
                    if href.startswith("//"):
                        href_full = "https:" + href
                    elif href.startswith("/"):
                        href_full = base_url + href
                    elif href.startswith("http"):
                        href_full = href
                    else:
                        href_full = base_url + "/" + href

                    # Попытка извлечь номер статьи из href
                    match = pattern.search(href_full)
                    if match:
                        article_number = match.group(1)

                # Генерируем уникальный ID
                unique_id = str(uuid.uuid4())

                result.append({
                    "id": unique_id,  # Уникальный идентификатор
                    "Название": title,
                    "Ссылка": href_full if href else None,
                    "Номер_источника_статьи": article_number
                })
        else:
            print(f"Div 'document-page__toc' не найден на странице {url}")
    except requests.RequestException as e:
        print(f"Ошибка при запросе {url}: {e}")

# Запись результата
with open('output1.json', 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=4)