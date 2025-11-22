import pygame

# Настройки экрана.
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Цвета.
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)

# Пути к файлам.
RECORD_FILE = "game_record.json"

# Баланс игры.
BASE_ENEMY_SPEED = 5.0
SPEED_INCREASE_INTERVAL = 5
ENEMY_SPAWN_BASE_CHANCE = 15

# Инициализация Pygame для настроек.
pygame.init()

# Шрифты.
FONT_LARGE = pygame.font.SysFont("monospace", 50)
FONT_MEDIUM = pygame.font.SysFont("monospace", 35) 
FONT_SMALL = pygame.font.SysFont("monospace", 25)