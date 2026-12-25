import time
import sys
import threading
import pygame

# --- Function to type text like human typing ---
def type_lyric(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.01)  # typing speed
    print()

# --- Function to play background music ---
def play_music():
    pygame.mixer.init()
    pygame.mixer.music.load("song.mp3")  # your song file
    pygame.mixer.music.play(-1)  # -1 means loop until lyrics end

# --- Lyrics ---
lyrics = [
    "Mein ab kyun hosh may aata nahi?",
    "Sukoon yeh dil kyun paata nahi?",
    "Kyun torrun khud se jo thay waaday",
    "Ke ab yeh ishq nibhaana nahi?",
    "Mein morrun tum se jo yeh chehra",
    "Dobara nazar milana nahi",
    "Yeh duniya jaanay mera dard",
    "Tujhe yeh nazar kyun aata nahi?",
    "Sohneya, yoon tera sharmana meri jaan naa lele"]

# --- Different delays (seconds) ---
delays = [1.0, 1.8, 2.1, 2.4, 1.7, 2.0, 1.9, 2.2,1.0,1.5]

# --- Start background music in another thread ---
music_thread = threading.Thread(target=play_music)
music_thread.start()

# --- Display message ---
print("One song for ❤️\n")
time.sleep(1.5)

# --- Type each lyric line ---
for i, line in enumerate(lyrics):
    type_lyric(line)
    time.sleep(delays[i])

# --- Stop music after lyrics ---
pygame.mixer.music.stop()

print("\n💫 End of lyrics 💫")
