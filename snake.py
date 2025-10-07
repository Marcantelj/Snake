import pygame, random

pygame.init()

# Set up display
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
display_surface = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
pygame.display.set_caption("Snake Game")

# FPS 
FPS = 20
clock = pygame.time.Clock()

# Variables and constants
SNAKE_SIZE = 20
head_x = WINDOW_WIDTH // 2
head_y = WINDOW_HEIGHT // 2

snake_dx = 0
snake_dy = 0

score = 0

apple_x = random.randint(0,WINDOW_WIDTH - SNAKE_SIZE)
apple_y = random.randint(40,WINDOW_HEIGHT - SNAKE_SIZE)

# Set colors
WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0) 
YELLOW = (255,255,0)
DARK_GREEN = (0,180,0)

# Font 
font = pygame.font.SysFont('gabriola', 32)

# Text
title_text = font.render('~~Snake Game~~', 1, WHITE, None)
title_rect = title_text.get_rect()
title_rect.center = (WINDOW_WIDTH//2, 15)

score_text = font.render(f'Score: {score}', 1, WHITE, None)
score_rect = title_text.get_rect()
score_rect.topright = (WINDOW_WIDTH + 70, 0)

game_over_text = font.render('Game Over', 1, RED, None)
game_over_rect = game_over_text.get_rect()
game_over_rect.center = (WINDOW_WIDTH//2, WINDOW_WIDTH//2)

continue_text = font.render('Press any button to play agian', 1, WHITE, None)
continue_rect = continue_text.get_rect()
continue_rect.center = (WINDOW_WIDTH//2, WINDOW_WIDTH//2 + 50)

# Sounds
eat_sound = pygame.mixer.Sound('Snake\pick_up_sound.wav')
eat_sound.set_volume(0.2)

# Set images (in this case, use simple rects... so just create their coordinates)
# For a rectangle you need (x,y,width,height)
apple_coord =  (apple_x,apple_y, SNAKE_SIZE, SNAKE_SIZE)
apple_rect = pygame.draw.rect(display_surface,RED,apple_coord)
head_coord = (head_x,head_y, SNAKE_SIZE, SNAKE_SIZE)
head_rect = pygame.draw.rect(display_surface,GREEN,head_coord)
body_coord = []


# The main game loop

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False # Exit on ESC key press
    
    display_surface.fill((0, 0, 0)) # Fill the screen with black
    
    # Check for key presses
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        snake_dy = -1 * SNAKE_SIZE
        snake_dx = 0
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        snake_dy = SNAKE_SIZE
        snake_dx = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        snake_dx = -1 * SNAKE_SIZE
        snake_dy = 0
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        snake_dx = SNAKE_SIZE
        snake_dy = 0
    if keys[pygame.K_DOWN]:
        snake_dx = -1 * SNAKE_SIZE
        snake_dy = 0
    
    # Add the head coordinate to the first index of the body coordiante list
    # This will essentially move all of the snakes body
    body_coord.insert(0,head_coord)
    body_coord.pop()
    

    # Update X,Y position of the snakes head
    head_x += snake_dx
    head_y += snake_dy
    head_coord = (head_x,head_y,SNAKE_SIZE,SNAKE_SIZE)

    if head_rect.x < 0 or head_rect.x > 600 or head_rect.y > 600  or head_rect.y < 39 or head_coord in body_coord:
        display_surface.blit(game_over_text,game_over_rect)
        display_surface.blit(continue_text,continue_rect)
        pygame.display.update()
            
        is_pause = True
        while is_pause:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    is_pause = False
                    running = False
                if event.type == pygame.KEYDOWN:
                    score = 0
                    head_x = WINDOW_WIDTH // 2
                    head_y = WINDOW_HEIGHT // 2
                    body_coord = []
                    snake_dx = 0
                    snake_dy = 0
                    is_pause = False

                    if event.key == pygame.K_ESCAPE:
                        is_pause = False
                        running = False

    # Check for collisions
    if head_rect.colliderect(apple_rect):
        score += 1
        eat_sound.play()
        apple_x = random.randint(40,WINDOW_WIDTH-SNAKE_SIZE)
        apple_y = random.randint(40,WINDOW_HEIGHT-SNAKE_SIZE)
        apple_coord = (apple_x,apple_y,SNAKE_SIZE,SNAKE_SIZE)
        body_coord.append(head_coord)

    # Blit HUD
    display_surface.blit(title_text,title_rect)
    score_text = font.render(f'Score: {score}', 1, WHITE, None)
    display_surface.blit(score_text,score_rect)
    pygame.draw.rect(display_surface, WHITE, (0,40,600,600), 1000)

    # Blit Assets
    for body in body_coord:
        pygame.draw.rect(display_surface, DARK_GREEN, body)
    head_rect = pygame.draw.rect(display_surface, GREEN, head_coord)
    apple_rect = pygame.draw.rect(display_surface, RED, apple_coord)

    # Update the display and tick clock
    pygame.display.update()
    clock.tick(FPS)

pygame.quit()