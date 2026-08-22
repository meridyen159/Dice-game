
import pygame
from random import randint
import pymunk

# Creating screen


pygame.init()
WIDTH = 1400  # Screen width in pixels
HEIGHT = 1120

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
SPACE = pymunk.Space()
SPACE.gravity = (0, 1000)


table = pygame.image.load("output/table.png").convert()
picture2 = pygame.image.load("output/dice roller.png").convert_alpha()
picture2 = pygame.transform.scale(picture2, (425, 250))
dice_nums = [
    pygame.image.load("output/num1.png").convert_alpha(),
    pygame.image.load("output/num2.png").convert_alpha(),
    pygame.image.load("output/num3.png").convert_alpha(),
    pygame.image.load("output/num4.png").convert_alpha(),
    pygame.image.load("output/num5.png").convert_alpha(),
]
rand_num = randint(0, len(dice_nums) - 1)
image_num = dice_nums[rand_num]

def choose_number():
    rand_num = randint(0, len(dice_nums) - 1)
    image_num = dice_nums[rand_num]
    dice_images[5] = image_num

dice_images = [
    pygame.image.load("output/dice1.png").convert_alpha(),
    pygame.image.load("output/dice2.png").convert_alpha(),
    pygame.image.load("output/dice3.png").convert_alpha(),
    pygame.image.load("output/dice4.png").convert_alpha(),
    pygame.image.load("output/dice5.png").convert_alpha(),
    image_num,
]


last_change = pygame.time.get_ticks()
last_change2 = pygame.time.get_ticks()

current = 0
FPS = 60


x = 70
y = 80


# Dice properties
dice_radius = 80
velocity_x = 10.3 # Horizontal speed
velocity_y = 3  # Vertical speed (starts at 0)
gravity = 1.4  # How fast things fall
bounce = 0.8  # Energy lost when bouncing
friction = 0.99  # Air resistance

def reset_dice():
    global x, y, dice_radius, velocity_x, velocity_y
    x = 70
    y = 80
    dice_radius = 80
    velocity_x = 10.3 # Horizontal speed
    velocity_y = 3  # Vertical speed (starts at 0)

reset_dice()


running = False
running2 = True




class Button(object):
    def __init__(self, position, size, filename, onePress=False):
        # load image
        self.image = pygame.image.load(filename)

        # resize button
        self.image = pygame.transform.scale(self.image, size)

        # create collision box and set position
        self.rect = self.image.get_rect(topleft=position)

        self.onePress = onePress
        self.alreadyPressed = False
    def draw(self, surface):
        surface.blit(self.image, self.rect)


    def check_press(self, ):
        global running2, running
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0]:
                print('mouse button pressed')
                choose_number()
                running2 = False
                reset_dice()
                startgame()
                return True
            elif not self.alreadyPressed:
                self.alreadyPressed = True

        return False

play_button = Button((590,100), (250,250), "output/button.png")

def startgame():
    global running
    running = True

def screencountinue():
    global running2, running, last_change, play_button
    while running2:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running2 = False
        screen.blit(table, (0, 0))
        screen.blit(picture2, (500, 0))
        play_button.check_press()
        play_button.draw(screen)
        screen.blit(dice_images[5], (x, y))
        pygame.display.flip()
        clock.tick(60)


screencountinue()





while running:
    SPACE.step(1 / 60.0)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    now = pygame.time.get_ticks()
    if now - last_change > 100:
        last_change = now
        current = (current + 1) % len(dice_images)

    velocity_y += gravity  # Gravity pulls down
    velocity_x *= friction  # Air slows things down


    # Move the ball
    x += velocity_x
    y += velocity_y


    if x <= dice_radius or x >= 1400 - dice_radius:
        velocity_x = -velocity_x * bounce
        x = max(dice_radius, min(1400 - dice_radius, x))

    # Bounce off ground and ceiling
    if y <= dice_radius or y >= 800 - dice_radius:
        velocity_y = -velocity_y * bounce
        y = max(dice_radius, min(800 - dice_radius, y))

    play_button.check_press()
    screen.blit(table, (0, 0))
    screen.blit(picture2, (500, 0))
    play_button.draw(screen)
    screen.blit(dice_images[current], (x, y))
    if x >= 1000:
        screen.blit(dice_images[5], (x, y))
        now = 0
        pygame.display.flip()
        print("if kontrolü:", x)
        running = False
        running2 = True
        screencountinue()
    events = pygame.event.get()
    pygame.display.flip()
    clock.tick(60)





pygame.quit()












