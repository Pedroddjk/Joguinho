import pygame

print('Setup Started')
from pygame.locals import *
pygame.init()
window = pygame.display.set_mode((600, 480))
print('Setup End')

print('Loop Started')
while True:
    #Check for all events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()#Close Window
            quit()
print('Loop end')