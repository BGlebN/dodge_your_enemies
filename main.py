import pygame
import sys
import random
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, FONT_LARGE, FONT_MEDIUM, FONT_SMALL
from entities import Player, Enemy
from game import DifficultyManager, CollisionManager, GameState
from systems import SaveSystem
from ui import MenuSystem, HUD

class DodgeGame:
    """Основной класс игры"""

    def __init__(self):
        """Инициализация игры"""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Уклоняйся от врагов!")
        
        # Создание систем
        self.menu_system = MenuSystem(FONT_LARGE, FONT_MEDIUM, FONT_SMALL)
        self.hud = HUD(FONT_MEDIUM, FONT_SMALL)
        self.difficulty_manager = DifficultyManager()
        self.collision_manager = CollisionManager()
        self.save_system = SaveSystem()
        
        # Инициализация шрифтов
        self.font_large = FONT_LARGE
        self.font_medium = FONT_MEDIUM
        self.font_small = FONT_SMALL
        
        # Игровые переменные
        self.clock = pygame.time.Clock()
        self.current_state = GameState.MENU
        self.score = 0
        self.high_score = self.save_system.load_record()
        
        # Игровые объекты
        self.player = None
        self.enemies = []
        
        # Индикаторы
        self.debug_mode = False
        self.last_fps = 0
        
        # Обеспечение существования файла рекорда
        self.save_system.ensure_record_file()

    def reset_game(self):
        """Сброс игры для новой сессии"""
        self.player = Player()
        self.enemies = []
        self.score = 0
        self.difficulty_manager = DifficultyManager()
        self.current_state = GameState.PLAYING
    
    def handle_events(self):
        """Обработка событий Pygame"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.current_state == GameState.PLAYING:
                        self.current_state = GameState.PAUSED
                    elif self.current_state == GameState.PAUSED:
                        self.current_state = GameState.MENU
                    elif self.current_state == GameState.MENU:
                        return False
                
                if event.key == pygame.K_SPACE:
                    if self.current_state == GameState.MENU:
                        self.reset_game()
                    elif self.current_state == GameState.GAME_OVER:
                        self.reset_game()
                    elif self.current_state == GameState.PAUSED:
                        self.current_state = GameState.PLAYING
                
                if event.key == pygame.K_F3:
                    self.debug_mode = not self.debug_mode
        
        # Управление игроком (только в состоянии PLAYING)
        if self.current_state == GameState.PLAYING and self.player:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                self.player.move_left()
            if keys[pygame.K_RIGHT]:
                self.player.move_right()
        
        return True
    
    def spawn_enemy(self):
        """Создание нового врага с учетом сложности"""
        if not self.player or not self.enemies:
            # Создаем первого врага сразу
            enemy = Enemy(self.difficulty_manager.current_speed)
            self.enemies.append(enemy)
            return
        
        spawn_chance = self.difficulty_manager.get_spawn_chance(self.score)
        if random.randint(1, spawn_chance) == 1:
            enemy = Enemy(self.difficulty_manager.current_speed)
            self.enemies.append(enemy)
    
    def update_game(self):
        """Обновление логики игры"""
        if self.current_state != GameState.PLAYING or not self.player:
            return
        
        # Создание врагов
        self.spawn_enemy()
        
        # Движение врагов
        for enemy in self.enemies:
            enemy.move()
        
        # Проверка врагов, вышедших за экран
        enemies_to_remove = self.collision_manager.check_off_screen_enemies(self.enemies)
        for enemy in enemies_to_remove:
            self.enemies.remove(enemy)
            self.score += 1
        
        # Увеличение сложности
        if self.difficulty_manager.update(self.score):
            for enemy in self.enemies:
                enemy.speed = self.difficulty_manager.current_speed
        
        # Проверка столкновений
        if self.collision_manager.check_player_collision(self.player, self.enemies):
            if self.score > self.high_score:
                self.high_score = self.score
                self.save_system.save_record(self.high_score)
            self.current_state = GameState.GAME_OVER
    
    def draw(self):
        """Отрисовка всей игры"""
        self.screen.fill((255, 255, 255))  # Белый фон
        
        if self.current_state == GameState.MENU:
            self.menu_system.draw_main_menu(self.screen, self.high_score)
        
        elif self.current_state == GameState.PLAYING and self.player:
            # Отрисовка игрока
            self.player.draw(self.screen)
            
            # Отрисовка врагов
            for enemy in self.enemies:
                enemy.draw(self.screen)
            
            # Отображение HUD
            self.hud.draw_game_hud(
                self.screen,
                self.score,
                self.high_score,
                self.difficulty_manager.get_difficulty_level(),
                self.difficulty_manager.get_current_speed()
            )
            
            # Отладочная информация
            if self.debug_mode:
                self.hud.draw_debug_info(self.screen, self.last_fps, len(self.enemies))
        
        elif self.current_state == GameState.GAME_OVER:
            is_new_record = self.score > self.high_score
            self.menu_system.draw_game_over(self.screen, self.score, self.high_score, is_new_record)
        
        elif self.current_state == GameState.PAUSED and self.player:
            # Отрисовка игрового поля даже в паузе
            self.player.draw(self.screen)
            for enemy in self.enemies:
                enemy.draw(self.screen)
            
            # Полупрозрачный оверлей
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 128))
            self.screen.blit(overlay, (0, 0))
            
            # Меню паузы
            self.menu_system.draw_pause_menu(self.screen, self.score)
        
        pygame.display.flip()
    
    def run(self):
        """Основной игровой цикл"""
        running = True
        while running:
            # Обработка событий
            running = self.handle_events()
            
            # Обновление логики
            self.update_game()
            
            # Отрисовка
            self.draw()
            
            # Ограничение FPS и отладка
            self.last_fps = self.clock.get_fps()
            self.clock.tick(FPS)
        
        # Завершение работы
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = DodgeGame()
    game.run()