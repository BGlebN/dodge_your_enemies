import pygame

class CollisionManager:
    """Управление проверкой столкновения"""

    def __init__(self):
        """Инициализация управления столкновений"""
        pass

    def check_player_collision(self, player, enemies):
        """
        Проверка столкновения игрока с врагами
        Возвращает True, если есть столкновение
        """
        player_rect = player.get_rect()

        for enemy in enemies:
            enemy_rect = enemy.get_rect()
            if player_rect.colliderect(enemy_rect):
                return True
        return False
    
    def check_off_screen_enemies(self, enemies):
        """
        Проверка врагов, вышедших за пределы экрана
        Возвращает список врагов, которые нужно удалить
        """
        enemies_to_remove = []
        for enemy in enemies:
            if enemy.is_off_screen():
                enemies_to_remove.append(enemy)
        return enemies_to_remove