import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLUE, GREEN, RED, BLACK

class MenuSystem:
    """Система управления меню и экранами"""
    
    def __init__(self, font_large, font_medium, font_small):
        """
        Инициализация системы меню
        :param font_large: Большой шрифт для заголовков
        :param font_medium: Средний шрифт для основного текста
        :param font_small: Маленький шрифт для инструкций
        """
        self.font_large = font_large
        self.font_medium = font_medium
        self.font_small = font_small

    def draw_main_menu(self, screen, high_score):
        """Отрисовка главного меню"""
        screen.fill(WHITE)

        # Заголовок.
        title_text = "УКЛОНИСЬ ОТ ВРАГОВ!"
        title_surface = self.font_large.render(title_text, True, BLUE)
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        screen.blit(title_surface, title_rect)

        # Рекорд.
        record_text = f"Рекорд: {high_score}"
        record_surface = self.font_medium.render(record_text, True, GREEN)
        record_rect = record_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(record_surface, record_rect)

        # Инструкция.
        instruction_text = "Нажмите ПРОБЕЛ для начала игры"
        instruction_surface = self.font_small.render(instruction_text, True, BLACK)
        instruction_rect = instruction_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.5))
        screen.blit(instruction_surface, instruction_rect)

        # Версия.
        version_text = "Версия 1.0"
        version_surface = self.font_small.render(version_text, True, BLACK)
        screen.blit(version_surface, (10, SCREEN_HEIGHT - 30))

    def draw_game_over(self, screen, score, high_score, is_new_record):
        """Отрисовка экрана окончания игры"""
        screen.fill(WHITE)

        # Заголовок.
        game_over_text = "ИГРА ОКОНЧЕНА!"
        game_over_surface = self.font_large.render(game_over_text, True, RED)
        game_over_rect = game_over_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        screen.blit(game_over_surface, game_over_rect)

        # Счёт.
        score_text = f"Ваш счёт: {score}"
        score_surface = self.font_medium.render(score_text, True, BLACK)
        score_rect = score_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(score_surface, score_rect)

        # Рекорд.
        if is_new_record:
            record_text = f"НОВЫЙ РЕКОРД! {high_score}"
            record_color = GREEN
        else:
            record_text = f"Рекорд: {high_score}"
            record_color = (0, 128, 0)  # Тёмно зелёный.

        record_surface = self.font_medium.render(record_text, True, record_color)
        record_rect = record_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        screen.blit(record_surface, record_rect)

        # Инструкции.
        instruction_text1 = "ПРОБЕЛ: начать новую игру"
        instruction_text2 = "ESC: выйти из игры"

        instruction_surface1 = self.font_small.render(instruction_text1, True, BLACK)
        instruction_surface2 = self.font_small.render(instruction_text2, True, BLACK)

        instruction_rect1 = instruction_surface1.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.5 - 20))
        instruction_rect2 = instruction_surface2.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.5 + 20))

        screen.blit(instruction_surface1, instruction_rect1)
        screen.blit(instruction_surface2, instruction_rect2)

    def draw_pause_menu(self, screen, score):
        """Отрисовка меню паузы"""
        screen.fill(WHITE)

        # Полупрозрачный фон.
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))    # Чёрный с полупрозрачностью.
        screen.blit(overlay, (0, 0))

        # Заголовок паузы.
        pause_text = "ПАУЗА"
        pause_surface = self.font_large.render(pause_text, True, (255, 255, 0)) # Жёлтый.
        pause_rect = pause_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        screen.blit(pause_surface, pause_rect)

        # Текущий счёт.
        score_text = f"Текущий счёт: {score}"
        score_surface = self.font_medium.render(score_text, True, WHITE)
        score_rect = score_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(score_surface, score_rect)

        # Инструкции.
        instruction_text1 = "ПРОБЕЛ: продолжить игру"
        instruction_text2 = "ESC: выйти из игры"

        instruction_surface1 = self.font_small.render(instruction_text1, True, WHITE)
        instruction_surface2 = self.font_small.render(instruction_text2, True, WHITE)

        instruction_rect1 = instruction_surface1.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.5 - 20))
        instruction_rect2 = instruction_surface2.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.5 + 20))

        screen.blit(instruction_surface1, instruction_rect1)
        screen.blit(instruction_surface2, instruction_rect2)