import pygame
import time
from mutagen.mp3 import MP3  # or mutagen.ogg, mutagen.wav, etc.

pygame.init()
pygame.mixer.music.load("C:\\Users\\DELL\\Downloads\\Tera mera rishta.mp3")

# Get total duration from file metadata
duration = int(MP3("C:\\Users\\DELL\\Downloads\\Tera mera rishta.mp3").info.length)  # seconds

def fmt(sec):
    return f"{sec // 60}:{sec % 60:02d}"

pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    pos = pygame.mixer.music.get_pos() // 1000  # ms → seconds
    print(f"\r{fmt(pos)} / {fmt(duration)}", end="", flush=True)
    time.sleep(0.5)

print()
pygame.quit()   
"""
    Flow of program :-
    Start → Load file → Duration nikalo → Play →
    Timer dikhate raho → Music khatam → Exit   
"""