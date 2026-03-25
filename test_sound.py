"""Quick test to verify the Mario pipe sound plays correctly."""

import os
import sys
import time
import pygame

sound_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mario_pipe.wav")

pygame.mixer.init()
sound = pygame.mixer.Sound(sound_file)
print(f"Playing: {sound_file}")
sound.play()

# Wait for sound to finish
time.sleep(sound.get_length() + 0.5)

pygame.mixer.quit()
print("Done.")
