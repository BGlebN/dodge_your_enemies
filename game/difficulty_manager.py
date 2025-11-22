class DifficultyManager:
    """Управление сложностью"""

    def __init__(self):
        """Инициализация управления сложности"""
        self.base_speed = 5.0
        self.current_speed = self.base_speed
        self.score_threshold = 5
        self.last_increase_score = 0
        self.max_speed = 15.0

    def update(self, current_score):
        """
        Обновление сложности на основе текущего счёта
        Возвращает True, если сложность была увеличина
        """
        if (current_score - self.last_increase_score >= self.score_threshold and self.current_speed < self.max_speed):
            self.current_speed += 0.5
            self.last_increase_score = current_score
            return True
        return False
    
    def get_spawn_chance(self, current_score):
        """
        Возвращает шанс появления врага (1 из N)
        Чем выше счёт, тем чаще появляются враги
        """
        base_chance = 20
        reduction = current_score // 10
        return max(5, base_chance - reduction)
    
    def get_difficulty_level(self):
        """Возвращает текущий уровень сложности"""
        return int((self.current_speed - self.base_speed) / 0.5) + 1
    
    def get_current_speed(self):
        """Возвращает текущую скорость врагов"""
        return round(self.current_speed, 1)