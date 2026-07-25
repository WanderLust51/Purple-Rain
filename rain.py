import pygame
from random import random

# screen
width = 1280
height = 720

# pygame setup
app = pygame.init()
# screen = pygame.display.set_mode((width, height), pygame.NOFRAME)
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Purple rain!')
clock = pygame.time.Clock()
running = True

def vertical(size, startcolor, endcolor):
                """
                Draws a vertical linear gradient filling the entire surface. Returns a
                surface filled with the gradient (numeric is only 2-3 times faster).
                """
                height = round(size[1])
                bigSurf = pygame.Surface((1,height)).convert_alpha()
                dd = 1.0/height
                sr, sg, sb, sa = startcolor
                er, eg, eb, ea = endcolor
                rm = (er-sr)*dd
                gm = (eg-sg)*dd
                bm = (eb-sb)*dd
                am = (ea-sa)*dd
                for y in range(height):
                    bigSurf.set_at((0,y),
                                    (int(sr + rm*y),
                                    int(sg + gm*y),
                                    int(sb + bm*y),
                                    int(sa + am*y))
                                )
                return pygame.transform.scale(bigSurf, size)            

class Drop:

    styles = ['8bit','realistic']

    style = '8bit'
    sizex = 8
    sizey = 20
    weight = 4
    y = -10
    x = 0
    z = 0
    velocity = 0
    wind = 0
    rot = 0

    def __init__(self, xpos, zpos, wind=0):
        self.x = xpos
        self.z = zpos
        self.velocity = (self.weight - float(zpos/2)) + 2
        
        self.rot = float(wind % 360)
        self.wind = wind
        #self.sizey = ysize
        self.sizex = self.sizex - float(zpos)
        self.sizey = self.sizey - float(zpos*1.5)
        

    def draw(self):
        
        self.y = self.y + self.velocity
        self.x = self.x + (wind/10)
        
        if self.style == '8bit':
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
        
        if self.style == 'realistic':

            
            pygame.draw.rect(screen, (128,0,128,255), [self.x + max(0, wind*1.1), self.y - round(self.sizex / 2), self.sizex, self.sizex], 0, border_radius=5) # head
            

            # tail = [[self.x, self.y],[self.x + self.sizex, self.y],[self.x, self.y - self.sizey],[self.x, self.y]]
            tail = [[0 + max(0, wind*1.1), self.sizey],
                    [self.sizex + max(0, wind*1.1), self.sizey],
                    [-wind*0.75 + 5, -5 + abs(wind / 1.5)]]
            surf2 = vertical((500 + abs(wind*1.5) * 1.25, self.sizey),(255,255,255,0),(128,0,128,255)).convert()
            
            tempSurf = pygame.Surface((self.sizex + abs(wind),self.sizey),pygame.SRCALPHA)
            pygame.draw.polygon(tempSurf, (255,255,255,255), tail)
            tempSurf.blit(surf2,(0,0),special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(tempSurf,(self.x, self.y - self.sizey))

    @classmethod
    def setStyle(cls,newstyle):
        if (newstyle in cls.styles):
            cls.style = newstyle

            if newstyle == cls.styles[0]: # 8bit
                cls.sizex = 8
                cls.sizey = 20

            if newstyle == cls.styles[1]: # realistic
                cls.sizex = 6
                cls.sizey = 80
    
    @classmethod
    def setWeight(cls, w):
        if isinstance(w, int):
            cls.weight = w
    
class World:
    background = (240,240,240)

    @classmethod
    def setTheme(cls, theme):
        if theme in ['light', 'dark']:
         if theme == 'light':
            cls.background = (240,240,240)
         if theme == 'dark':
            cls.background = (30,30,30)
        else: cls.background = (240,240,240)

def dropListing():
    xpos = int(random()*(width+500)) - 250
    zpos = int(random()*depth)
    ysize = int(random()*6) + 16

    newDrop = Drop(xpos, zpos, wind)
    drops.append(newDrop)

def toggleFullScreen():
    width = 200
    height = 200

drops = []
cooldown = 0
timer = 1

# - - - - - - - - - CONFIG - - - - - - - - - - - - - - - - - - - -
wind = 0
depth = 6
ratio = 60 #Around n times per second

Drop.setStyle('realistic')
Drop.setWeight(4) #standard: 4
World.setTheme('light')
# - - - - - - - - - CONFIG - - - - - - - - - - - - - - - - - - - -

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.MOUSEWHEEL:
            action = event.dict.get('y')
            wind = wind + action

        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False
            if event.key == pygame.K_F11:
                toggleFullScreen()

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(World.background)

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