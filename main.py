import pygame
from joystick import ArduinoJoystick

# Init pygame
pygame.init()

# Scherm instellingen
screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("2D Multiplayer Shooter - Arduino Controls")

# Clock
clock = pygame.time.Clock()

# Importeer je bestaande player classes
from player import Player

# Maak twee spelers
player1 = Player(x=50, y=screen_height // 2, color=(0, 255, 0))   # Groen
# player2 = Player(x=screen_width - 100, y=screen_height // 2, color=(255, 0, 0))  # Rood

# Sluit Arduino’s aan (pas COM-poorten aan!)
joystick1 = ArduinoJoystick(port="COM3")   # Player 1
# joystick2 = ArduinoJoystick(port="COM4")   # Player 2

# Game loop
running = True
while running:
    screen.fill((0, 0, 0))  # Zwart achtergrond

    # Pygame events (voor afsluiten)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Player 1 controls ---
    dir1 = joystick1.get_direction()
    if dir1 == "UP":
        player1.move_up()
    elif dir1 == "DOWN":
        player1.move_down()
    elif dir1 == "LEFT":
        player1.move_left()
    elif dir1 == "RIGHT":
        player1.move_right()

    data1 = joystick1.read_input()
    if data1 and data1["a"] == 1:
        player1.shoot()

    # --- Player 2 controls ---
    # dir2 = joystick2.get_direction()
    # if dir2 == "UP":
    #     player2.move_up()
    # elif dir2 == "DOWN":
    #     player2.move_down()
    #
    # data2 = joystick2.read_input()
    # if data2:
    #     if data2["a"] == 0:  # knop A ingedrukt
    #         player2.shoot()

    # Update & teken spelers
    player1.update(screen)
    # player2.update(screen)

    # Refresh scherm
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
