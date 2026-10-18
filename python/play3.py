import pygame
import time

pygame.init()
pygame.mixer.music.load("C:\\Users\\DELL\\Downloads\\Tera mera rishta.mp3")
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    pos = pygame.mixer.music.get_pos()  # milliseconds
    minutes = pos // 60000
    seconds = (pos % 60000) // 1000
    print(f"\r{minutes}:{seconds:02d}", end="", flush=True)
    time.sleep(0.5)

pygame.quit()