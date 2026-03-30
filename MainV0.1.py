import pygame
import time
import os
import sys
import random
import pygame.mixer
import pygame.font
from collections import deque
import ctypes #for interactions with the Windows API    



# Machine Learning Algorithm needs to be implemented 
def ai_snake_move(source , obstacle , destination , just_ate):


    #debug info
    print("Source : " + str(source))
    print( "Obstacles : "+ str(obstacle))
    print ("Dest : " + str(destination))

    x_diff = abs(source[0] - destination[0])
    y_diff = abs(source[1] - destination[1])

    print('diff : ', x_diff ,' ', y_diff)
    
    if(x_diff > y_diff ):
        if(source[0] < destination[0]):
            direction = 1
        elif(source[0]> destination[0]):
            direction = 3
    
    else:
        if(source[1] < destination[1]):
            direction = 2
        elif(source[1] > destination[1]):
            direction = 4

    #randomly decide the AI direction 
    #direction = random.randint(1 , 4)

    if(just_ate > 0 ):

        if(x_diff > y_diff):
            if(source[0] < destination[0]):
                direction = 3
            elif(source[0]> destination[0]):
                direction = 1
            
        else:
            if(source[1] < destination[1]):
                direction = 4
            elif(source[1] > destination[1]):
                direction = 2
        
        if(source[0] < 10 or source[0] > width - 20):
            if(source[1] > height/2):
                direction = 4
            else:
                direction = 2
        
        if(source[1] < 10 or source[1] > height - 20):
            if(source[0] > width/2):
                direction = 3
            else:
                direction = 1

    if(direction == 1):
        direct = 'RIGHT'
    elif(direction == 2):
        direct = 'DOWN'
    elif(direction == 3):
        direct = 'LEFT'
    elif(direction == 4):
        direct = 'UP'


    return direct

# Initialize Pygame
pygame.init()
pygame.mixer.init()

screen_info = pygame.display.Info()


# Set up display
width = screen_info.current_w
height = screen_info.current_h
screen = pygame.display.set_mode((width, height))            #window width and height 
pygame.display.set_caption("Snake Game Dev V0.1")            #title for the window
opacity_val = 0.5

opacity = ctypes.c_uint32(int(100))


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



#setting the appropriate path for dependancies
# Get the base path of the script's directory
base_path = os.path.dirname(os.path.abspath(__file__))


# Load game sound paths
game_level_music_path = os.path.join(base_path, "sound", "game-level-music.wav")
level_starts_path = os.path.join(base_path, "sound", "level-starts.wav")
eating_apple_path = os.path.join(base_path, "sound", "eating-apple.wav")
dead_notification_path = os.path.join(base_path, "sound", "dead-notification.wav")

# Load game sounds
game_level_music = pygame.mixer.Sound(game_level_music_path)
level_starts = pygame.mixer.Sound(level_starts_path)
eating_apple = pygame.mixer.Sound(eating_apple_path)
dead_notification = pygame.mixer.Sound(dead_notification_path)



#session flag represents the infinite loop the game runs for it to exit only when exit is pressed 
session_flag = True
while session_flag == True:

    

    #resetting the score and level vars
    level_counter = 1
    score = 0
    last_score_update = 0
    game_speed = 15

    # Snake properties
    snake_pos = [100, 50]
    snake_body = [[100, 50], [90, 50], [80, 50],[70, 50],[60, 50],[50, 50],[40, 50] ]
    snake_direction = 'RIGHT'
    change_to = snake_direction
    current_direction = snake_direction

    food_pos = [random.randrange(1, (width//10)) * 10,
                random.randrange(1, (height//10)) * 10]
    food_spawn = True

    # Game session flags
    game_over = False    #used to check game over
    pause_flag = False   #used to pause the game
    game_sound_on = True
    zero_score_flag = True  #used to render the level 1 text exclusively
    ai_mode_flag = False   #used in case of the ai
    just_ate = 0
    loop_steps_ai = 4


    # Clear the screen
    screen.fill(background_colour)

    # Highscore functionality logic
    highscore_path = os.path.join(base_path, "snake.txt")


    if not os.path.exists(highscore_path):
        print(f"The file '{highscore_path}' does not exist.")
        file_content = """highscore:0
playername:Player1"""


        file_path = highscore_path

        with open(file_path, "w") as file:
            file.write(file_content)


    # Read the highscore from the file
    with open(highscore_path, "r") as file:
        lines = file.readlines()

    highscore = 0

    for line in lines:
        key, value = line.strip().split(":")
        if key.strip() == "highscore":
            try:
                highscore = int(value.strip()) # variable highscore
            except ValueError:
                print("Error: Highscore is not a valid integer in the file.")
    print(f"Highscore: {highscore}")


    #set the game music
    #if(game_sound_on):game_level_music.play(-1)  #-1 puts it in an infinite loop
    
    # Load the start screen text
    start_text = font.render("SNAKE GAME", True, (255, 191, 102))
    start_text_rect = start_text.get_rect(center=(width // 2, 100))

    play_text = mid_font.render("PLAY", True, (255, 255, 255))
    play_text_rect = play_text.get_rect(center=(width // 2, height // 2 -75))

    ai_mode_text = mid_font.render("AI MODE", True, (255, 255, 255))
    ai_mode_text_rect = ai_mode_text.get_rect(center=(width// 2, height // 2 -25))

    highscore_text = mid_font.render("HIGH SCORE : " + str(highscore), True, (255, 255, 255))
    highscore_text_rect = highscore_text.get_rect(center=(width // 2, height // 2 + +25))

    exit_text = mid_font.render("EXIT", True, (255, 255, 255))
    exit_text_rect = exit_text.get_rect(center=(width // 2, height // 2 + 75))

    #display the loaded text
    screen.blit(start_text, start_text_rect)
    screen.blit(play_text, play_text_rect)
    screen.blit(ai_mode_text, ai_mode_text_rect)
    screen.blit(highscore_text, highscore_text_rect)
    screen.blit(exit_text, exit_text_rect)
    pygame.display.update()


    # waits till the user selects any input 
    choice_made = False
    while not choice_made:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if play_text_rect.collidepoint(event.pos):
                    choice_made = True
                    
                elif ai_mode_text_rect.collidepoint(event.pos):
                    ai_mode_flag = True
                    choice_made = True
                    
                elif exit_text_rect.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()


    
    # Main game loop
    while not game_over:
        for event in pygame.event.get():

            # useful when user tries to close the widow by himself
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # checks for the keyboard input 

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    pause_flag = True
                if event.key == pygame.K_UP:
                    change_to = 'UP'
                if event.key == pygame.K_DOWN:
                    change_to = 'DOWN'
                if event.key == pygame.K_LEFT:
                    change_to = 'LEFT'
                if event.key == pygame.K_RIGHT:
                    change_to = 'RIGHT'

        # limitation on turning and Validation of direction
        # this is necessary to avoid the sake from making 180 degree turns instantly

        if change_to == 'UP' and not snake_direction == 'DOWN':
            snake_direction = 'UP'
        if change_to == 'DOWN' and not snake_direction == 'UP':
            snake_direction = 'DOWN'
        if change_to == 'LEFT' and not snake_direction == 'RIGHT':
            snake_direction = 'LEFT'
        if change_to == 'RIGHT' and not snake_direction == 'LEFT':
            snake_direction = 'RIGHT'



        '''
        snake_pos is a list that holds the current position of the snake's head in the game world. 
        It's a two-element list where :
        
        the first element (snake_pos[0]) represents the x-coordinate (horizontal position) of the snake's head
        the second element (snake_pos[1]) represents the y-coordinate (vertical position) of the snake's head.

        '''
        while pause_flag == True:

            pause_text = font.render("PAUSE", True , (67, 12, 5))
            pause_text_rect = pause_text.get_rect(center=(width // 2, height // 2))
            screen.blit(pause_text, pause_text_rect)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                        pause_flag = False

        # Moving the snake
        if snake_direction == 'UP':
            snake_pos[1] -= 10
        if snake_direction == 'DOWN':
            snake_pos[1] += 10
        if snake_direction == 'LEFT':
            snake_pos[0] -= 10
        if snake_direction == 'RIGHT':
            snake_pos[0] += 10

        
        '''

        the following section of the code handles the growth of the snake's body when it eats food and keeps it constant when the snake is starving 

        1. Inserting a copy of the snake's head position (snake_pos) at the beginning of the snake_body list. 
        This effectively adds a new segment to the snake's body, extending it in the direction the snake is moving.
        this means the snake body is just a list of the positions the snake head has been to (after initial body spawn)


        It adds a new segment to the front of the body and removes the last segment (tail) if no food was eaten 
        ensuring that the snake's length remains constant unless it eats.
        
        '''

        # Snake body growing mechanism
        snake_body.insert(0, list(snake_pos))
        if snake_pos[0] == food_pos[0] and snake_pos[1] == food_pos[1]:
            food_spawn = False

            if(game_sound_on):eating_apple.play()
            score = score + 1
            just_ate = loop_steps_ai
            loop_steps_ai = loop_steps_ai + 1

 
        else:
            snake_body.pop()   #this is important to ensure length
            #print(snake_body)  

        # this is the food spawning mechanism which spawns food when the board is empty

        if not food_spawn:

            # for score less than 25 the food won't spawn close to edges
            if(score < 25):
                food_pos = [random.randrange(5, (width  // 10) - 5) * 10 , random.randrange(5, (height // 10) - 5) * 10]
            else:
                food_pos = [random.randrange(1, (width  // 10)) * 10 , random.randrange(1, (height // 10)) * 10]

            food_spawn = True

        #setting the text at the top right 
        score_text = small_font.render("Speed : " + str(game_speed) + " Score : " + str(score) + " Level : " + str(level_counter), True, (255, 255, 255))
        score_text_rect = score_text.get_rect(topright=(width - 10, 10))

        

        #clear the screen after previous render
        screen.fill(background_colour)
        '''
        In the following  lines of code : 
        the for loop runs for each segment of the snake body
        for each segment it draws the rectangle with pygame.draw.rect(surface , colour , pygame.rect(pos[top left corner X co-ordinate], pos[top left corner y co-ordinate] , 10px , 10px))
        '''

        #for loop to draw the snake body
        for pos in snake_body:
            pygame.draw.rect(screen, snake_colour, pygame.Rect(pos[0], pos[1], 10, 10))

        # draw the food
        pygame.draw.rect(screen, food_colour, pygame.Rect(food_pos[0], food_pos[1], 10, 10))
        
        # draw the score text
        screen.blit(score_text, score_text_rect)







        # activates the input from AI when AI mode is on
        if ai_mode_flag:
            

            ai_tag_text = small_font.render("AI MODE ON", True, (0, 255, 0))
            ai_tag_text_rect = ai_tag_text.get_rect(topright=(width // 10 + 45, 10))
            screen.blit(ai_tag_text, ai_tag_text_rect)

            snake_body_AI = snake_body.copy()
            head_pos = snake_body[0]  #taking head position
            snake_body_AI.pop(0)      #removing the head from the obstacles

            ai_direction = ai_snake_move(head_pos , snake_body_AI , food_pos , just_ate)
            print('AI Direction : ' + str(ai_direction))
            if ai_direction:
                change_to = ai_direction


            # resolution of conflict
            if change_to == 'UP' and current_direction == 'DOWN':
                change_to = 'LEFT'
            if change_to == 'DOWN' and current_direction == 'UP':
                change_to = 'RIGHT'
            if change_to == 'LEFT' and current_direction == 'RIGHT':
                change_to = 'DOWN'
            if change_to == 'RIGHT' and current_direction == 'LEFT':
                change_to = 'UP'

            print("current direction : " + str(change_to))
            current_direction = change_to
            just_ate = just_ate - 1
            '''
if((change_to == 'UP' and current_direction == 'DOWN') or (change_to == 'DOWN' and current_direction == 'UP') or (change_to == 'LEFT' and current_direction == 'RIGHT') or (change_to == 'RIGHT' and current_direction == 'LEFT') ):
    #calculate the safe directions 
'''

            









        # Level change logic 


        #check increments
        score_diff = score - last_score_update

        #increase the gamespeed by 2 when the score increase by 5
        if score_diff > 4:
            
            
            level_counter = level_counter + 1
            last_score_update = score
            game_speed = game_speed + 2


            new_level_text = font.render("LEVEL " + str(level_counter), True, (67, 12, 5))
            new_level_text_rect = new_level_text.get_rect(center=(width // 2, height // 2))
            screen.blit(new_level_text, new_level_text_rect)
            pygame.display.update()
            if(game_sound_on):level_starts.play()#level sound
            pygame.time.wait(2000)

        if zero_score_flag:
            new_level_text = font.render("LEVEL " + str(level_counter), True, (67, 12, 5))
            new_level_text_rect = new_level_text.get_rect(center=(width // 2, height // 2))
            screen.blit(new_level_text, new_level_text_rect)
            pygame.display.update()
            if(game_sound_on):level_starts.play()
            pygame.time.wait(2000)
            zero_score_flag = False

        


        #game over coditions 

        #game over text
        game_over_text = font.render("GAME OVER", True, (67, 12, 5)) 
        game_over_text_rect = game_over_text.get_rect(center=(width // 2, height // 2))


        #checks for game over
        
        if snake_pos[0] < 0 or snake_pos[0] > width - 10: #checks if the snake touches walls 

            game_over = True
            
            screen.blit(game_over_text, game_over_text_rect)
            
            pygame.display.update()
            if(game_sound_on):dead_notification.play()

        if snake_pos[1] < 0 or snake_pos[1] > height - 10:
            
            game_over = True
            screen.blit(game_over_text, game_over_text_rect)
            
            pygame.display.update()
            if(game_sound_on):dead_notification.play()

        for block in snake_body[1:]:
            if snake_pos[0] == block[0] and snake_pos[1] == block[1]:
                game_over = True
                screen.blit(game_over_text, game_over_text_rect)
                if(game_sound_on):dead_notification.play()
                pygame.display.update()

        if game_over:
            if(score > highscore):
                
                new_highscore = score

                with open(highscore_path, "w") as file:
                    for line in lines:
                       key, value = line.strip().split(":")
                       if key.strip() == "highscore":
                        file.write(f"highscore:{new_highscore}\n")
                       else:
                           file.write(line)



            pygame.time.wait(2000)
        ctypes.windll.dwmapi.DwmSetWindowAttribute( ctypes.windll.user32.GetParent(pygame.display.get_wm_info()["window"]), 2, ctypes.byref(opacity), 4, )
        pygame.display.update()
        fps.tick(game_speed)

pygame.quit()
sys.exit()

''' '''