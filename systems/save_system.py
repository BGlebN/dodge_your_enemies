import json
import os
from settings import RECORD_FILE

class SaveSystem:
    """Система сохранения и загрузки данных"""

    @staticmethod
    def load_record():
        """
        Загрузка рекорда из файла
        Возвращает 0, если файл не существует или произошла ошибка
        """
        if os.path.exists(RECORD_FILE):
            try:
                with open(RECORD_FILE, 'r') as f:
                    data = json.load(f)
                    return data.get('record', 0)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Ошибка при загрузке рекорда: {e}")
                return 0
        return 0
    
    @staticmethod
    def save_record(record):
        """
        Сохранение рекорда в файл
        """
        try:
            with open(RECORD_FILE, 'w') as f:
                json.dump({'record': record}, f, indent=2)
            print(f"Рекорд {record} успешно сохранён")
        except IOError as e:
            print(f"Ошибка при сохранении рекорда: {e}")

    @staticmethod
    def ensure_record_file():
        """Создание файла рекорда, если он не существует"""
        if not os.path.exists(RECORD_FILE):
            try:
                with open(RECORD_FILE, 'w') as f:
                    json.dump({'record': 0}, f, indent=2)
                print("Файл рекорда создан")
            except IOError as e:
                print(f"Ошибка при создании файла рекорда: {e}")