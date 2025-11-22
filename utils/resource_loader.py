import pygame
import os
import sys

class ResourceLoader:
    """Загрузчик ресурсов (изображений, звуков и т.д.)"""

    @staticmethod
    def load_image(path, size=None):
        """
        Загрузка изображения
        :param path: Путь к файлу изображения
        :param size: Кортеж (width, height) для изменения размера
        :return: Surface с изображением
        """
        try:
            if not os.path.exists(path):
                # Если файл не существует, создаём заглушку.
                surface = pygame.Surface((50, 50))
                surface.fill((255, 0, 255)) # Фиолетовый цвет для отладки.
                pygame.draw.rect(surface, (0, 0, 0), surface.get_rect(), 2)
                return surface
            
            image = pygame.image.load(path).convert_alpha()
            if size:
                image = pygame.transform.scale(image, size)
            return image
        except pygame.error as e:
            print(f"Ошибка загрузки изображения {path}: {e}")
            # Создание заглушки.
            surface = pygame.Surface((50, 50))
            surface.fill((255, 0, 255))
            return surface
        
    @staticmethod
    def load_sound(path):
        """
        Загрузка звука
        :param path: Путь к файлу звука
        :return: Sound объект или None, если загрузка не удалась
        """
        try:
            if os.path.exists(path):
                return pygame.mixer.Sound(path)
            return None
        except pygame.error as e:
            print(f"Ошибка загрузки звука {path}: {e}")
            return None
        
    @staticmethod
    def get_asset_path(relative_path):
        """
        Получение абсолютного пути к ресурсу
        :param relative_path: Относительный путь к ресурсу
        :return: Абсолютный путь
        """
        try:
            # PyInstaller создаёт временную папку _MEIPASS
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")

        return os.path.join(base_path, relative_path)