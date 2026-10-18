"""import pygame
pygame.mixer.init()
pygame.mixer.music.load('d:Choliya Ke Hook Raja Ji.mp3')
pygame.mixer.music.play()
# Keep the script running to allow playback
import time
while pygame.mixer.music.get_busy():
    time.sleep(1) """
import pygame
import sys
import os
pygame.init()
pygame.mixer.init()
# Set your audio file path
song = "C:\\"""  """Users\\DELL\\Downloads\\Lagai Dihi Choliya Ke Hook Raja Ji.mp3"  # <-- change this to your file
if not os.path.exists(song):
    print(f"File '{song}' not found!")
    sys.exit()
pygame.mixer.music.load(song)
pygame.mixer.music.play()
print(f"Playing: {song}")
print("Press Enter to stop...")
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
    if sys.stdin in [s for s in sys.stdin]:
        pass
# Wait for user input to stop
input()
pygame.mixer.music.stop()
pygame.quit()