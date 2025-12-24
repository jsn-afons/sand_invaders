import pygame
import os

WIDTH, HEIGHT = 900, 500
WINDOW  = pygame.display.set_mode((WIDTH, HEIGHT))
WHITE = (255, 255, 255)
BROWN = (137,81,41)
BLACK = (0,0,0)
FPS = 120 # Frames per second
SHIP_WIDTH, SHIP_HEIGHT = 55, 40
VEL = 5 # Velocity
BULLET_VEL = 7 # Bullet velocity
MAX_BULLETS = 5

pygame.display.set_caption('Sand Invaders')

YELLOW_SPACESHIP_IMG = pygame.image.load(os.path.join('assets', 'spaceship_yellow.png'))
YELLOW_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(YELLOW_SPACESHIP_IMG, (SHIP_WIDTH, SHIP_HEIGHT)), 90)

RED_SPACESHIP_IMG = pygame.image.load(os.path.join('assets', 'spaceship_red.png'))
RED_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(RED_SPACESHIP_IMG, (SHIP_WIDTH, SHIP_HEIGHT)), 270)

BORDER = pygame.Rect(WIDTH/2 - 5 , 0 , 10 , HEIGHT)

def draw_window(red, yellow):
    WINDOW.fill(BROWN)
    pygame.draw.rect(WINDOW, WHITE, BORDER) 
    WINDOW.blit(YELLOW_SPACESHIP, (yellow.x, yellow.y))
    WINDOW.blit(RED_SPACESHIP, (red.x, red.y))
    pygame.display.update()

def yellow_movement(yellow, keys_pressed):
    global VEL
    #----- Yellow Movement ------#
    if keys_pressed[pygame.K_a] and yellow.x - VEL > 0: #Left
        yellow.x -= VEL
    if keys_pressed[pygame.K_d] and yellow.x + VEL < BORDER.x - SHIP_WIDTH: #Right
        yellow.x += VEL
    if keys_pressed[pygame.K_w] and yellow.y - VEL > 0: #Up
        yellow.y -= VEL
    if keys_pressed[pygame.K_s] and yellow.y + VEL < HEIGHT - SHIP_HEIGHT - 15: #Down
        yellow.y += VEL

def red_movement(red, keys_pressed):
    global VEL
 #----- Red Movement ------#
    if keys_pressed[pygame.K_LEFT] and red.x - VEL > BORDER.x + BORDER.width: #Left
        red.x -= VEL
    if keys_pressed[pygame.K_RIGHT] and red.x + VEL < WIDTH - SHIP_WIDTH: #Right
        red.x += VEL
    if keys_pressed[pygame.K_UP] and red.y - VEL > 0: #Up
        red.y -= VEL
    if keys_pressed[pygame.K_DOWN] and red.y + VEL < HEIGHT - SHIP_HEIGHT - 15: #Down
        red.y += VEL

def main(): 
    red = pygame.Rect(625, 250, SHIP_WIDTH, SHIP_HEIGHT)
    yellow = pygame.Rect(225, 250, SHIP_WIDTH, SHIP_HEIGHT)

    red_bullets = []
    yellow_bullets = []

    run = True
    clock = pygame.time.Clock()
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False 
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LCTRL and len(yellow_bullets) <= MAX_BULLETS:
                    bullet = pygame.Rect(yellow.x + yellow.width, yellow.y + yellow.height/2)
                    yellow_bullets.append(bullet)
                if event.key == pygame.K_RCTRL and len(red_bullets) <= MAX_BULLETS:
                    bullet = pygame.Rect(red.x, red.y + red.height/2, 10)
                    red_bullets.append(bullet)

            print(red_bullets)
            print(yellow_bullets)
        #----- Movement ------#
        keys_pressed = pygame.key.get_pressed()
        yellow_movement(yellow, keys_pressed)
        red_movement(red, keys_pressed)
        
        
        draw_window(red, yellow)
    pygame.quit()

if __name__ == "__main__":
    main()