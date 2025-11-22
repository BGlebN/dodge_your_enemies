import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, BLUE

class Player:
    """Класс игрока, которым управляет пользователь"""

    def __init__(self):
        """Инициализация игрока"""
        self.size = 50
        self.reset_position()
        self.speed = 7
        self.color = BLUE
        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

    def reset_position(self):
        """Сброс позиции игрока в начальное положение"""
        self.x = SCREEN_WIDTH // 2 - self.size // 2
        self.y = SCREEN_HEIGHT - self.size - 10

    def get_rect(self):
        """Возвращает прямоугольник для проверки столкновений"""
        self.rect.x = self.x
        self.rect.y = self.y
        return self.rect
    
    def move_left(self):
        """Движение игрока влево"""
        if self.x > 0:
            self.x -= self.speed

    def move_right(self):
        """Движение игрока вправо"""
        if self.x < SCREEN_WIDTH - self.size:
            self.x += self.speed

    def draw(self, screen):
        """Отрисовка игрока на экране"""
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))