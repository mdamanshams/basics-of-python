import pygame
import sys

pygame.init()
pygame.mixer.music.load("C:\\Users\\DELL\\Downloads\\Tera mera rishta.mp3")
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)

pygame.quit()   