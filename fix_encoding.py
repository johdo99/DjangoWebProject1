import os

# Расширения файлов для проверки
EXTENSIONS = {'.py', '.html', '.css', '.js'}

def repair_mojibake(directory):
    count = 0
    for root, dirs, files in os.walk(directory):
        if '.git' in dirs: dirs.remove('.git')
        if '__pycache__' in dirs: dirs.remove('__pycache__')
        if '.vs' in dirs: dirs.remove('.vs')

        for file in files:
            if os.path.splitext(file)[1] in EXTENSIONS:
                file_path = os.path.join(root, file)
                repair_file(file_path)

def repair_file(file_path):
    try:
        # 1. Читаем файл как UTF-8 (текущее испорченное состояние)
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Эвристика: если в файле нет типичных для "кракозябр" символов, пропускаем
        # Î (I с крышкой) часто заменяет 'О', ð (eth) заменяет 'р', è заменяет 'и' и т.д.
        if not any(char in content for char in 'Îòêðîéèà'): 
            return

        # 2. Пытаемся восстановить
        # Кодируем в cp1252 (превращаем символы Îòêðîé обратно в байты, которыми они были)
        # Декодируем как cp1251 (читаем эти байты как русские буквы)
        try:
            fixed_content = content.encode('cp1252').decode('cp1251')
        except UnicodeEncodeError:
            # Если не получилось закодировать в 1252, значит там уже есть символы, которых нет в этой кодировке
            # Скорее всего файл не испорчен или испорчен иначе
            return 
        except UnicodeDecodeError:
            return

        # 3. Если восстановление прошло и текст изменился, сохраняем
        if fixed_content != content:
            # Проверка: если появились русские буквы, считаем успехом
            if any(ord(c) > 1000 for c in fixed_content):
                print(f"🔧 Исправлен: {file_path}")
                # Сохраняем сразу в правильном UTF-8
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(fixed_content)
                    
    except Exception as e:
        print(f"Ошибка при обработке {file_path}: {e}")

if __name__ == "__main__":
    current_folder = os.getcwd()
    print(f"Лечим файлы в папке: {current_folder}")
    repair_mojibake(current_folder)
    print("Готово. Проверьте файлы.")