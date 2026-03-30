import pygame
from random import random

# screen
width = 1280
height = 720

# pygame setup
app = pygame.init()
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Purple rain!')
clock = pygame.time.Clock()
running = True

class Drop:
    sizex = 8
    sizey = 20
    weight = 4
    y = -10
    x = 0
    z = 0
    velocity = 0
    wind = 0
    rot = 0

    def __init__(self, xpos, zpos, ysize, wind=0):
        self.x = xpos
        self.z = zpos
        self.velocity = (self.weight - float(zpos/2)) + 2
        
        self.rot = float(wind % 360)
        self.wind = wind
        self.sizey = ysize
        self.sizex = self.sizex - float(zpos)
        self.sizey = self.sizey - float(zpos*1.5)
        

    def draw(self):
        self.y = self.y + self.velocity
        self.x = self.x + (wind/10)
        #pygame.draw.rect(screen,'purple',(self.x,self.y,self.sizex,self.sizey))

        imageOrig = pygame.Surface((self.sizex, self.sizey))
        imageOrig.set_colorkey('BLACK') 
        # imageOrig = pygame.Surface((20, 1))  
        imageOrig.fill('purple')  
        image = imageOrig.copy()  
        image.set_colorkey('BLACK')
        rect = image.get_rect()  
        rect.center = (self.x, self.y)


        oldCenter = rect.center  
        newImage = pygame.transform.rotate(imageOrig, self.rot)  
        rect = newImage.get_rect()  
        rect.center = oldCenter  
        screen.blit(newImage , rect)

def dropListing():
    xpos = int(random()*(width+500)) - 250
    zpos = int(random()*depth)
    ysize = int(random()*6) + 16

    newDrop = Drop(xpos, zpos, ysize, wind)
    drops.append(newDrop)

cooldown = 0
timer = 1
drops = []

wind = 0
depth = 6
ratio = 60 #Around n times per second

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.MOUSEWHEEL:
            action = event.dict.get('y')
            wind = wind + action

        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill((240,240,240))

    # RENDER YOUR GAME HERE


    # Cooldown managment and drop making
    if not cooldown or cooldown<0:
        if ratio<=0:
            ratio = 1
        cooldown = int((random()*60) - ratio)

        dropListing()

        if cooldown<0:
            i = 0
            while i < int(-cooldown/20):
                dropListing()
                i = i+1
        

    #Draw every drop
    for i in range(len(drops)):
        #xpos = drops[i][1]
        drops[i].draw()
        
    #Delete old drops

    j = 0
    for i in range(len(drops)-10):
        
        if drops[i].y >= height:
            del drops[i]
            j = j+1
    # if j>1: print(j, 'deleted')

    # flip() the display to put your work on screen
    pygame.display.flip()

    cooldown = cooldown - 1
    timer = timer + 1
    clock.tick(60)  # limits FPS to 60

pygame.quit()

print('')
print('Drops:',len(drops))