import pygame
import random
import sys

# Инициализация Pygame.
pygame.init()

# Настройка окна.
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Уклоняйся от врагов!")

# Цвета.
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Игрок.
player_size = 50
player_x = WIDTH // 2 - player_size // 2
player_y = HEIGHT - player_size - 10
player_speed = 7

# Враги.
enemy_size = 30
enemy_list = []
enemy_speed = 5

# Счёт.
score = 0
font = pygame.font.SysFont("monospace", 35)

# Создание врага.
def create_enemy():
    x_pos = random.randint(0, WIDTH - enemy_size)
    y_pos = 0 - enemy_size
    enemy_list.append([x_pos, y_pos])

# Движение врагов.
def move_enemies():
    global score
    for enemy in enemy_list:
        enemy[1] += enemy_speed
        if enemy[1] > HEIGHT:
            enemy_list.remove(enemy)
            score += 1

# Проверка столкновений.
def check_collision(player_rect):
    for enemy in enemy_list:
        enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
        if player_rect.colliderect(enemy_rect):
            return True
    return False

# Основной цикл игры.
clock = pygame.time.Clock()
game_over = False

while not game_over:
    # Обработка событий.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Управление игроком.
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    # Создание врагов.
    if random.randint(1, 20) == 1:
        create_enemy()

    # Логика игры.
    move_enemies()
    player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
    if check_collision(player_rect):
        game_over = True

    # Отрисовка.
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_size, player_size))

    for enemy in enemy_list:
        pygame.draw.rect(screen, RED, (enemy[0], enemy[1], enemy_size, enemy_size))

    # Отображение счёта.
    score_text = font.render(f"счёт: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)  # 60 FPS.

# Экран окончания игры.
screen.fill(WHITE)
game_over_text = font.render(f"Игра окончена! Счёт: {score}", True, RED)
screen.blit(game_over_text, (WIDTH // 2 - 200, HEIGHT // 2))
pygame.display.flip()
pygame.time.wait(3000)  # Ждать 3 секунды.
pygame.quit()