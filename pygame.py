import pygame
import random

pygame.init()
w = 500
h = 500
a = pygame.display.set_mode((w, h))
a.fill((100, 255, 100))

# Snake settings
x = 232
y = 234
width = 15
height = 20
vel = 10
dir_x = 0
dir_y = 0
snakelist = [[x, y]]  # Starting with the head of the snake
len_of_thesnake = 1  # Initial length of the snake

# Food settings
food_x = 50
food_y = 100
food_width = 15
food_height = 15

run = True
while run:
    pygame.time.delay(100)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    # Snake movement controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and dir_x == 0:
        dir_x = -vel
        dir_y = 0
    if keys[pygame.K_RIGHT] and dir_x == 0:
        dir_x = vel
        dir_y = 0
    if keys[pygame.K_UP] and dir_y == 0:
        dir_y = -vel
        dir_x = 0
    if keys[pygame.K_DOWN] and dir_y == 0:
        dir_y = vel
        dir_x = 0

    # Update snake head position
    x += dir_x
    y += dir_y

    # Wrap snake around the screen
    if x < 0:
        x = w
    elif x > w:
        x = 0
    if y < 0:
        y = h
    elif y > h:
        y = 0

    # Add the new head position to the snake
    snake_head = [x, y]
    snakelist.append(snake_head)

    # Check if the snake is eating food
    if x == food_x and y == food_y:
        food_x = random.randint(0, (w - food_width) // vel) * vel
        food_y = random.randint(0, (h - food_height) // vel) * vel
        len_of_thesnake += 1  # Increase snake length
    else:
        # Remove the tail if not growing
        if len(snakelist) > len_of_thesnake:
            del snakelist[0]

    # Check if the snake collides with itself
    if snake_head in snakelist[:-1]:
        print("Game Over!")
        run = False

    # Draw everything
    a.fill((100, 255, 100))  # Clear screen
    apple = pygame.draw.rect(a, (255, 0, 0), (food_x, food_y, food_width, food_height))  # Food
    for segment in snakelist:
        pygame.draw.rect(a, (0, 50, 0), (segment[0], segment[1], width, height))  # Snake segments

    pygame.display.update()

pygame.quit()
