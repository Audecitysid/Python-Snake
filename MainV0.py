import pygame
import os
import sys
import random
import pygame.mixer
import pygame.font


# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Set up display
width, height = 1100, 700
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game Dev V0")

# Colors
background_colour = (0, 53, 63)
food_colour = (252, 78, 3)
snake_colour = (255, 191, 102)

# Font setup
font = pygame.font.Font(None, 100)
small_font = pygame.font.Font(None, 36)
mid_font = pygame.font.Font(None, 50)


# FPS controller
fps = pygame.time.Clock()

'''
code file is Main.py whose path is D:\My Codes\Python\project1\Main.py
'''


#******************************************************************************************************
# Get the base path of the script's directory
base_path = os.path.dirname(os.path.abspath(__file__))

# Construct relative paths for the sound files
game_level_music_path = os.path.join(base_path, "sound", "game-level-music.wav")
level_starts_path = os.path.join(base_path, "sound", "level-starts.wav")
eating_apple_path = os.path.join(base_path, "sound", "eating-apple.wav")
dead_notification_path = os.path.join(base_path, "sound", "dead-notification.wav")

# Load game sounds
game_level_music = pygame.mixer.Sound(game_level_music_path)
level_starts = pygame.mixer.Sound(level_starts_path)
eating_apple = pygame.mixer.Sound(eating_apple_path)
dead_notification = pygame.mixer.Sound(dead_notification_path)

#game_level_music.play(-1)
#*****************************************************************************************************
session_flag = True
while session_flag == True:
        
    #set up level
    level_counter = 1
    score = 0
    last_score_update = 0
    game_speed = 15


    # Snake properties
    snake_pos = [100, 50]
    snake_body = [[100, 50], [90, 50], [80, 50],[70, 50],[60, 50],[50, 50],[40, 50] ]
    snake_direction = 'RIGHT'
    change_to = snake_direction

    # Food properties 
    food_pos = [random.randrange(1, (width//10)) * 10,
                random.randrange(1, (height//10)) * 10]
    food_spawn = True

    # Game over flag
    game_over = False
    pause_flag = False
    initial_flag = True
    start_screen = True
    zero_score_flag = True
    
    # Clear the screen
    screen.fill(background_colour)

    # Render start screen text
    start_text = font.render("SNAKE GAME", True, (255, 191, 102))
    start_text_rect = start_text.get_rect(center=(width // 2, 100))

    play_text = mid_font.render("PLAY", True, (255, 255, 255))
    play_text_rect = play_text.get_rect(center=(width // 2, height // 2))
    exit_text = mid_font.render("EXIT", True, (255, 255, 255))
    exit_text_rect = exit_text.get_rect(center=(width // 2, height // 2 + 50))

    # Draw start screen options
    screen.blit(start_text, start_text_rect)
    screen.blit(play_text, play_text_rect)
    screen.blit(exit_text, exit_text_rect)

    pygame.display.update()

    # Check for user input in the start screen
    choice_made = False
    while not choice_made:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if play_text_rect.collidepoint(event.pos):
                    choice_made = True
                    start_screen = False
                elif exit_text_rect.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()
    game_over_text = font.render("GAME OVER", True, (67, 12, 5)) 
    game_over_text_rect = game_over_text.get_rect(center=(width // 2, height // 2))

    # Main game loop
    while not game_over:
        for event in pygame.event.get():

            
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if start_screen:
                level_starts.play()

            # Handling arrow keys
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    change_to = 'UP'
                if event.key == pygame.K_DOWN:
                    change_to = 'DOWN'
                if event.key == pygame.K_LEFT:
                    change_to = 'LEFT'
                if event.key == pygame.K_RIGHT:
                    change_to = 'RIGHT'

        

        # Validation of direction
        if change_to == 'UP' and not snake_direction == 'DOWN':
            snake_direction = 'UP'
        if change_to == 'DOWN' and not snake_direction == 'UP':
            snake_direction = 'DOWN'
        if change_to == 'LEFT' and not snake_direction == 'RIGHT':
            snake_direction = 'LEFT'
        if change_to == 'RIGHT' and not snake_direction == 'LEFT':
            snake_direction = 'RIGHT'

        # Moving the snake
        if snake_direction == 'UP':
            snake_pos[1] -= 10
        if snake_direction == 'DOWN':
            snake_pos[1] += 10
        if snake_direction == 'LEFT':
            snake_pos[0] -= 10
        if snake_direction == 'RIGHT':
            snake_pos[0] += 10

        # Snake body growing mechanism
        snake_body.insert(0, list(snake_pos))
        if snake_pos[0] == food_pos[0] and snake_pos[1] == food_pos[1]:
            food_spawn = False
            eating_apple.play()
            score = score + 1
        else:
            snake_body.pop()

        if not food_spawn:
            food_pos = [random.randrange(1, (width // 10)) * 10,
                        random.randrange(1, (height // 10)) * 10]
            food_spawn = True

        # Score Text
        score_text = small_font.render("Speed : " + str(game_speed) + " Score : " + str(score) + " Level : " + str(level_counter), True, (255, 255, 255))
        score_text_rect = score_text.get_rect(topright=(width - 10, 10))

        # Draw everything
        screen.fill(background_colour)
        for pos in snake_body:
            pygame.draw.rect(screen, snake_colour, pygame.Rect(pos[0], pos[1], 10, 10))
        pygame.draw.rect(screen, food_colour, pygame.Rect(
            food_pos[0], food_pos[1], 10, 10))
        screen.blit(score_text, score_text_rect)

        # Level increment
        score_diff = score - last_score_update

        if score_diff > 4:
            level_counter = level_counter + 1
            last_score_update = score

            game_speed = game_speed + 2

            

            new_level_text = font.render("LEVEL " + str(level_counter), True, (67, 12, 5))
            new_level_text_rect = new_level_text.get_rect(center=(width // 2, height // 2))
            screen.blit(new_level_text, new_level_text_rect)
            pygame.display.update()
            level_starts.play()
            pygame.time.wait(2000)

        if zero_score_flag:
            new_level_text = font.render("LEVEL " + str(level_counter), True, (67, 12, 5))
            new_level_text_rect = new_level_text.get_rect(center=(width // 2, height // 2))
            screen.blit(new_level_text, new_level_text_rect)
            pygame.display.update()
            level_starts.play()
            pygame.time.wait(2000)
            zero_score_flag = False

        if pause_flag:
            pause_flag = False

        # Game Over conditions
        if snake_pos[0] < 0 or snake_pos[0] > width - 10:
            game_over = True
            screen.blit(game_over_text, game_over_text_rect)
            pygame.display.update()
            dead_notification.play()
        if snake_pos[1] < 0 or snake_pos[1] > height - 10:
            game_over = True
            screen.blit(game_over_text, game_over_text_rect)
            pygame.display.update()
            dead_notification.play()

        # Touching the snake body
        for block in snake_body[1:]:
            if snake_pos[0] == block[0] and snake_pos[1] == block[1]:
                game_over = True
                screen.blit(game_over_text, game_over_text_rect)
                dead_notification.play()
                pygame.display.update()

        if game_over:
            pygame.time.wait(2000)

        # Refresh screen should always be placed last in the loop
        pygame.display.update()
        fps.tick(game_speed)

# Quit the game
pygame.quit()
sys.exit()


    

# Quit the game

pygame.quit()
sys.exit()


'''
Overall, this code provides a functional Snake game. However, there might be some areas for improvement or additional features you could consider adding, such as keeping score, displaying the score on the screen, adding game sounds, implementing different levels of difficulty, or improving the game's aesthetics.
'''