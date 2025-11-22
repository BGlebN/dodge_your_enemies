import pygame
import random
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, RED

class Enemy:
    def __init__(self, speed):
        """Инициализация врага"""
        self.size = 30
        self.reset_position()
        self.speed = speed
        self.color = RED
        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

    def reset_position(self):
        """Сброс позиции врага в начальное положение"""
        self.x = random.randint(0, SCREEN_WIDTH - self.size)
        self.y = -self.size

    def move(self):
        """Движение врага вниз"""
        self.y += self.speed

    def is_off_screen(self):
        """Проверка, вышел ли враг за пределы экрана"""
        return self.y > SCREEN_HEIGHT
    
    def get_rect(self):
        """Возвращает прямоугольник для проверки столкновений"""
        self.rect.x = self.x
        self.rect.y = self.y
        return self.rect
    
    def draw(self, screen):
        """Отрисовка врага на экране"""
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))