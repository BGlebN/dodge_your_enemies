from enum import Enum

class GameState(Enum):
    """Перечисление состояний игры"""
    MENU = 0
    PLAYING = 1
    GAME_OVER = 2
    PAUSED = 3