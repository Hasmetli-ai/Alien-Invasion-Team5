from sys import exit
import pygame
from Settings import Settings
def run_game():
    pygame.init()
    running=True
    ai_settings=Settings()
    background=pygame.image.load("Alien_invasion_BG.jpg")
    screen=pygame.display.set_mode((ai_settings.screen_width,ai_settings.screen_height),pygame.SCALED)
    pygame.display.set_caption("Alien Invasion")
    clock=pygame.time.Clock()
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_F11:
                    pygame.display.toggle_fullscreen()
                elif event.key==pygame.K_ESCAPE:  
                    running=False
        screen.fill((0,0,0))
        screen.blit(background,(0,0))
        pygame.display.flip()
        clock.tick(60)
run_game()
pygame.quit()
exit()