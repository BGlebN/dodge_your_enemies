import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, GREEN

class HUD:
    """Система отображения информации на экране"""

    def __init__(self, font_medium, font_small):
        """
        Инициализация HUD
        :param font_medium: Средний шрифт для основной информации
        :param font_small: Маленький шрифт для дополнительной информации
        """
        self.font_medium = font_medium
        self.font_small = font_small

    def draw_game_hud(self, screen, score, high_score, difficulty_level, enemy_speed):
        """Отрисовка HUD во время игры"""
        # Счет
        score_text = f"Счет: {score}"
        score_surface = self.font_medium.render(score_text, True, BLACK)
        screen.blit(score_surface, (10, 10))
        
        # Рекорд
        record_text = f"Рекорд: {high_score}"
        record_surface = self.font_medium.render(record_text, True, GREEN)
        screen.blit(record_surface, (10, 50))
        
        # Уровень сложности
        level_text = f"Уровень: {difficulty_level}"
        level_surface = self.font_small.render(level_text, True, BLACK)
        screen.blit(level_surface, (SCREEN_WIDTH - 200, 10))
        
        # Скорость врагов
        speed_text = f"Скорость: {enemy_speed}"
        speed_surface = self.font_small.render(speed_text, True, BLACK)
        screen.blit(speed_surface, (SCREEN_WIDTH - 200, 40))

    def draw_debug_info(self, screen, fps, enemy_count):
        """Отрисовка отладочной информации (опционально)"""
        debug_text = f"FPS: {fps:.1f} | Врагов: {enemy_count}"
        debug_surface = self.font_small.render(debug_text, True, (128, 128, 128))
        screen.blit(debug_surface, (10, SCREEN_HEIGHT - 30))