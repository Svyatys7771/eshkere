import pygame
 
pygame.init()
screen = pygame.display.set_mode((1000, 1000))
quit_game = False
done = False
WIDTH = 480 
HEIGHT = 600
FPS = 60  
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
clock = pygame.time.Clock()

class Rocket(pygame.sprite.Sprite):
   def __init__(self, posx, posy, width, height, speed, color):
        self.posx = posx
        self.posy = posy
        self.width = width
        self.height = height
        self.speed = speed
        self.color = color
        self.geekRect = pygame.Rect(posx, posy, width, height)
        self.geek = pygame.draw.rect(screen, self.color, self.geekRect)
    def display(self):
        self.geek = pygame.draw.rect(screen, self.color, self.geekRect)
    def update(self, yFac):
        self.posy = self.posy + self.speed*yFac
        if self.posy <= 0:
            self.posy = 0
        elif self.posy + self.height >= HEIGHT:
            self.posy = HEIGHT-self.height
        self.geekRect = (self.posx, self.posy, self.width, self.height)
    def displayScore(self, text, score, x, y, color):
        text = font20.render(text+str(score), True, color)
        textRect = text.get_rect()
        textRect.center = (x, y)
        screen.blit(text, textRect)
    def getRect(self):
        return self.geekRect
    
class Ball:
    def __init__(self, posx, posy, radius, speed, color):
        self.posx = posx
        self.posy = posy
        self.radius = radius
        self.speed = speed
        self.color = color
        self.xFac = 1
        self.yFac = -1
        self.ball = pygame.draw.circle(
            screen, self.color, (self.posx, self.posy), self.radius)
        self.firstTime = 1
    def display(self):
        self.ball = pygame.draw.circle(
            screen, self.color, (self.posx, self.posy), self.radius)
    def update(self):
        self.posx += self.speed*self.xFac
        self.posy += self.speed*self.yFac
        if self.posy <= 0 or self.posy >= HEIGHT:
            self.yFac *= -1
        if self.posx <= 0 and self.firstTime:
            self.firstTime = 0
            return 1
        elif self.posx >= WIDTH and self.firstTime:
            self.firstTime = 0
            return -1
        else:
            return 0
    def reset(self):
        self.posx = WIDTH//2
        self.posy = HEIGHT//2
        self.xFac *= -1
        self.firstTime = 1
    def hit(self):
        self.xFac *= -1
    def getRect(self):
        return self.ball
    
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game = True
            done = True
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            is_blue = not is_blue
        
    pressed = pygame.key.get_pressed()
    if pressed[pygame.K_UP]:
        y -= 3
    if pressed[pygame.K_DOWN]:
        y += 3
    if pressed[pygame.K_LEFT]:
        x -= 3
    if pressed[pygame.K_RIGHT]:
        x += 3
        
    screen.fill((0, 0, 0))
        
    pygame.draw.rect(screen, color, pygame.Rect(x, y, 60, 60))
        
    pygame.display.flip()
    clock.tick(60)
    
    if quit_game:
        pygame.quit()
