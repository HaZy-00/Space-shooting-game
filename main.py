import os
import pygame

pygame.font.init()
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 900, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Sky Shooter")

try: 
    BG = pygame.transform.scale(pygame.image.load("assets\sky.jpg"), (WIDTH, HEIGHT))
except Exception:
    print("Error loading background image. Please ensure the file exists in the 'assets' directory.")
    BG = pygame.Surface((WIDTH, HEIGHT))
    BG.fill((0, 0, 0)) 

BULLET_FIRE_SOUND = pygame.mixer.Sound(os.path.join('assets', 'gun.mp3'))
BULLET_HIT_SOUND = pygame.mixer.Sound(os.path.join('assets', 'crashing.mp3'))
GAME_OVER_SOUND = pygame.mixer.Sound(os.path.join('assets', 'game over.mp3'))

Health_FONT = pygame.font.SysFont('comicsans', 40)
WINNER_FONT = pygame.font.SysFont('comicsans', 100)

FPS = 60

VEL = 5
BULLET_VEL = 7
MAX_BULLETS = 3

SPACESHIP_WIDTH, SPACESHIP_HEIGHT = 100, 80

YELLOW_HIT = pygame.USEREVENT + 1
RED_HIT = pygame.USEREVENT + 2

RED_HEALTH = 10
YELLOW_HEALTH = 10

SPACESHIP_YELLOW = pygame.image.load(os.path.join('assets','yel.png'))
YELLOW_SIZE = pygame.transform.scale(SPACESHIP_YELLOW, (SPACESHIP_WIDTH, SPACESHIP_HEIGHT))
SPACESHIP_RED = pygame.image.load(os.path.join('assets','red.png'))                                                  
RED_SIZE = pygame.transform.scale(SPACESHIP_RED, (SPACESHIP_WIDTH, SPACESHIP_HEIGHT))

# Setup mixer with more channels
pygame.mixer.set_num_channels(8)
hit_sound_channel = pygame.mixer.Channel(1)
hit_sound_start_time = 0
HIT_DURATION_MS = 30  # Duration in milliseconds

def draw(red, yellow, red_bullets, yellow_bullets, YELLOW_HEALTH, RED_HEALTH):
    WIN.blit(BG, (0, 0))

    red_health_text = Health_FONT.render("Health: " + str(RED_HEALTH), 1, (255, 255, 255))
    yellow_health_text = Health_FONT.render("Health: " + str(YELLOW_HEALTH), 1, (255, 255, 255))

    WIN.blit(red_health_text, (WIDTH - red_health_text.get_width() - 10, 10))
    WIN.blit(yellow_health_text, (10, 10))

    WIN.blit(YELLOW_SIZE, (yellow.x, yellow.y))
    WIN.blit(RED_SIZE, (red.x, red.y))


    for bullet in yellow_bullets:
        pygame.draw.rect(WIN, (255, 255, 0), bullet)

    for bullet in red_bullets:
        pygame.draw.rect(WIN, (255, 0, 0), bullet)

    pygame.display.update()


def yellow_movement(keys_pressed, yellow):
    if keys_pressed[pygame.K_a] and yellow.x - 5 > 0:  # LEFT
        yellow.x -= VEL
    if keys_pressed[pygame.K_d] and yellow.x + 5 + yellow.width < WIDTH/2:  # RIGHT
        yellow.x += VEL
    if keys_pressed[pygame.K_w] and yellow.y - 5 > 0:  # UP
        yellow.y -= VEL
    if keys_pressed[pygame.K_s] and yellow.y + 5 + yellow.height < HEIGHT:  # DOWN
        yellow.y += VEL

def red_movement(keys_pressed, red):
    if keys_pressed[pygame.K_LEFT] and red.x - 5 > WIDTH/2:  # LEFT
        red.x -= VEL
    if keys_pressed[pygame.K_RIGHT] and red.x + 5 + red.width < WIDTH:  # RIGHT
        red.x += VEL
    if keys_pressed[pygame.K_UP] and red.y - 5 > 0:  # UP
        red.y -= VEL
    if keys_pressed[pygame.K_DOWN] and red.y + 5 + red.height < HEIGHT:  # DOWN
        red.y += VEL 

def handle_bullets(yellow_bullets, red_bullets, yellow, red):
    for bullet in yellow_bullets:
        bullet.x += BULLET_VEL
        if red.colliderect(bullet):
            pygame.event.post(pygame.event.Event(RED_HIT))
            yellow_bullets.remove(bullet)
        elif bullet.x > WIDTH:
            yellow_bullets.remove(bullet)

    for bullet in red_bullets:
        bullet.x -= BULLET_VEL
        if yellow.colliderect(bullet):
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            red_bullets.remove(bullet)
        elif bullet.x < 0:
            red_bullets.remove(bullet)  
def draw_winner_with_buttons(text):
    BUTTON_FONT = pygame.font.SysFont('comicsans', 50)
    BUTTON_WIDTH = 200
    BUTTON_HEIGHT = 60
    BORDER_WIDTH = 3
    CORNER_RADIUS = 15
    
    # Button positions
    resume_button = pygame.Rect(WIDTH/2 - BUTTON_WIDTH - 20, HEIGHT/2 + 80, BUTTON_WIDTH, BUTTON_HEIGHT)
    quit_button = pygame.Rect(WIDTH/2 + 20, HEIGHT/2 + 80, BUTTON_WIDTH, BUTTON_HEIGHT)
    
    waiting = True
    while waiting:
        WIN.blit(BG, (0, 0))
        
        # Draw winner text
        draw_text = WINNER_FONT.render(text, 1, (255, 255, 255))
        WIN.blit(draw_text, (WIDTH/2 - draw_text.get_width()/2, HEIGHT/2 - draw_text.get_height()/2 - 100))
        
        # Get mouse position for hover effect
        mouse_pos = pygame.mouse.get_pos()
        
        # Resume button with hover effect
        resume_hover = resume_button.collidepoint(mouse_pos)
        resume_color = (0, 255, 0) if resume_hover else (100, 200, 100)
        resume_border_width = 5 if resume_hover else BORDER_WIDTH
        pygame.draw.rect(WIN, resume_color, resume_button, resume_border_width, border_radius=CORNER_RADIUS)
        resume_text = BUTTON_FONT.render('Resume', 1, resume_color)
        WIN.blit(resume_text, (resume_button.x + resume_button.width/2 - resume_text.get_width()/2, 
                               resume_button.y + resume_button.height/2 - resume_text.get_height()/2))
        
        # Quit button with hover effect
        quit_hover = quit_button.collidepoint(mouse_pos)
        quit_color = (255, 0, 0) if quit_hover else (200, 100, 100)
        quit_border_width = 5 if quit_hover else BORDER_WIDTH
        pygame.draw.rect(WIN, quit_color, quit_button, quit_border_width, border_radius=CORNER_RADIUS)
        quit_text = BUTTON_FONT.render('Quit', 1, quit_color)
        WIN.blit(quit_text, (quit_button.x + quit_button.width/2 - quit_text.get_width()/2, 
                             quit_button.y + quit_button.height/2 - quit_text.get_height()/2))
        
        pygame.display.update()
        
        # Handle button clicks
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return 'quit'
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if resume_button.collidepoint(mouse_pos):
                    return 'resume'
                elif quit_button.collidepoint(mouse_pos):
                    return 'quit'
        
        pygame.time.Clock().tick(60)

def main():
    red = pygame.Rect(700, 250, SPACESHIP_WIDTH, SPACESHIP_HEIGHT)
    yellow = pygame.Rect(100, 250, SPACESHIP_WIDTH, SPACESHIP_HEIGHT)

    red_bullets = []
    yellow_bullets = []
    
    red_health = RED_HEALTH
    yellow_health = YELLOW_HEALTH

    clock = pygame.time.Clock()
    run = True
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LCTRL and len(yellow_bullets) < MAX_BULLETS:
                    yellow_bullets.append(pygame.Rect(yellow.x + yellow.width, yellow.y + yellow.height//2 - 2, 10, 5))
                    BULLET_FIRE_SOUND.play()

                if event.key == pygame.K_RCTRL and len(red_bullets) < MAX_BULLETS:
                    red_bullets.append(pygame.Rect(red.x, red.y + red.height//2 - 2, 10, 5))
                    BULLET_FIRE_SOUND.play()

            if event.type == YELLOW_HIT:
                yellow_health -= 1
                 
            if event.type == RED_HIT:
                red_health -= 1
                
        winner_text = ""
        if red_health <= 0:
            winner_text = "Yellow Wins!"

        if yellow_health <= 0:
            winner_text = "Red Wins!"
            
        if winner_text != "":
            BULLET_HIT_SOUND.play()
            pygame.time.wait(int(BULLET_HIT_SOUND.get_length() * 1000))
            GAME_OVER_SOUND.play()
            result = draw_winner_with_buttons(winner_text)
            if result == 'quit':
                pygame.quit()
                return
            elif result == 'resume':
                return main()  # Restart the game
            run = False
            break

        keys_pressed = pygame.key.get_pressed()
        yellow_movement(keys_pressed, yellow)
        red_movement(keys_pressed, red)

        handle_bullets(yellow_bullets, red_bullets, yellow, red)

        draw(red, yellow, red_bullets, yellow_bullets, yellow_health, red_health)

if __name__=="__main__":
    main()