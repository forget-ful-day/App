from flask import Flask, Response
import os

app = Flask(__name__)

def read_ascii_art():
    """Читает ASCII арт из файла"""
    try:
        with open('ascii_art.txt', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return "ASCII ART не найден!"

def read_test_file():
    """Читает тестовый файл"""
    try:
        with open('test_file.txt', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return "Тестовый файл не найден!"

@app.route('/')
def home():
    """Главная страница с ASCII артом и содержимым тестового файла"""
    ascii_art = read_ascii_art()
    test_content = read_test_file()
    
    response_text = f"""
{ascii_art}

{'='*50}
ТЕСТОВЫЙ ФАЙЛ:
{'='*50}

{test_content}
{'='*50}

Сервер работает на Render.com
Запрос выполнен: curl {os.environ.get('RENDER_EXTERNAL_HOSTNAME', 'localhost')}
"""
    return Response(response_text, mimetype='text/plain')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
