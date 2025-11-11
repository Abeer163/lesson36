import pygame
import random

sw,sh = 500, 400
move_speed = 5
font_size = 72

pygame.init()

bg_image = pygame.transform.scale(pygame.image.load("C:\Users\rehma\OneDrive\Desktop\python code files Abeer\lesson36\beach.jpg"),(sw,sh))

font = pygame.font.SysFont("Times New Roman", font_size)

class Sprite(pygame.sprite.Sprite):

    def __init__(self, color,height,width):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(pygame.Color("dodgerblue"))
        pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()
        
    def move(self,x_change,y_change):
        self.rect.x = max(min(self.rect.x+x_change,sw-self.rect.width),0)
        self.rect.y = max(min(self.rect.y+y_change,sh-self.rect.height),0)

screen = pygame.display.set_mode((sw,sh))
pygame.display.set_caption("Sprite Collision")
all_sprites = pygame.sprite.Group()

sp1 = Sprite(pygame.Color("black"), 20,30)
sp1.rect.x, sp1.rect.y = random.randint(0,sw-sp1.rect.width), random.randint(0,sh-sp1.rect.height)
all_sprites.add(sp1)

sp2 = Sprite(pygame.Color("red"), 20,30)
sp2.rect.x, sp2.rect.y = random.randint(0,sw-sp2.rect.width), random.randint(0,sh-sp2.rect.height)
all_sprites.add(sp2)

running,won = True, False
clock = pygame.time.clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.k_x):
            running = False
    
    if not won:
        keys = pygame.key.get_pressed()
        x_change = (keys[pygame.K_RIGHT] -keys[pygame.K_LEFT]) * move_speed
        y_change = (keys[pygame.K_DOWN] -keys[pygame.K_UP]) * move_speed

        if sp1.rect.colliderect(sp2.rect):
            all_sprites.remove(sp2)
            won = True

    screen.blit(bg_image, (0, 0))
    all_sprites.draw(screen)

    if won:
        win_text = font.render("You win!", True, pygame.Color("black"))
        screen.blit(win_text, ((sw-win_text.get_width()) // 2, (sh-win_text.get_height()) // 2))

    pygame.display.flip()
    clock.tick(90)

pygame.quit()