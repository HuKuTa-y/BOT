import os
import requests
from bs4 import BeautifulSoup
import json
import re
import uuid

# Основные папки
base_folder = 'data'
laws_folder = os.path.join(base_folder, 'laws')
codeks_folder = os.path.join(base_folder, 'codeks')

os.makedirs(laws_folder, exist_ok=True)
os.makedirs(codeks_folder, exist_ok=True)

json_files = ['laws.json', 'codeks.json']
documents = []

# Загружаем данные
for json_file in json_files:
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
        # добавим поле для определения типа
        for item in data:
            item['source_type'] = 'laws' if json_file == 'laws.json' else 'codeks'
        documents.extend(data)

base_url = "https://www.consultant.ru/"
result = []

pattern = re.compile(r'/document/cons_doc_LAW_(\d+)/')

for doc in documents:
    relative_link = doc.get("Ссылка")
    if not relative_link:
        continue

    # Формируем полный URL
    if relative_link.startswith("//"):
        url = "https:" + relative_link
    elif relative_link.startswith("/"):
        url = base_url + relative_link
    elif relative_link.startswith("http"):
        url = relative_link
    else:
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
                href_full = None

                if href:
                    if href.startswith("//"):
                        href_full = "https:" + href
                    elif href.startswith("/"):
                        href_full = base_url + href
                    elif href.startswith("http"):
                        href_full = href
                    else:
                        href_full = base_url + "/" + href

                    match = pattern.search(href_full)
                    if match:
                        article_number = match.group(1)

                    # Получаем содержимое статьи
                    article_response = requests.get(href_full, timeout=10)
                    article_response.raise_for_status()
                    article_soup = BeautifulSoup(article_response.text, 'html.parser')

                    # Предположим, что содержимое в div с классом 'article-content'
                    content_div = article_soup.find('div', class_='article-content')
                    if content_div:
                        content_text = content_div.get_text(separator='\n', strip=True)
                    else:
                        content_text = "Нет содержимого или не найдено."

                    # Определяем папку назначения
                    folder_path = laws_folder if doc['source_type'] == 'laws' else codeks_folder

                    # Получаем название или номер закона/кодекса
                    # Предположим, что в JSON есть поле "Название" или "Номер"
                    filename_base = None
                    if 'Название' in doc:
                        filename_base = doc['Название']
                    elif 'Номер' in doc:
                        filename_base = str(doc['Номер'])
                    else:
                        filename_base = "статья"

                    # Очистка названия для имени файла
                    filename_base = re.sub(r'[\\/*?:"<>|]', "_", filename_base)

                    # Создаем имя файла, включающее номер, название или UUID
                    filename = f"{filename_base}_{article_number if article_number else uuid.uuid4()}.txt"
                    save_path = os.path.join(folder_path, filename)

                    # Записываем содержимое в файл
                    with open(save_path, 'w', encoding='utf-8') as f:
                        f.write(f"{title}\n\n{content_text}")

                    # Добавляем информацию о статье в результат
                    result.append({
                        "id": str(uuid.uuid4()),
                        "Название": title,
                        "Ссылка": href_full,
                        "Номер_источника_статьи": article_number,
                        "файл": save_path
                    })

        else:
            print(f"Div 'document-page__toc' не найден на странице {url}")
    except requests.RequestException as e:
        print(f"Ошибка при запросе {url}: {e}")

# Сохраняем итоговый JSON
with open('output1.json', 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=4)