"""
FRC Pipe Music - Plays Mario pipe sound when NetworkTables flags are triggered.

Connects to an FRC robot's NetworkTables server and watches for boolean
flags (e.g. "inTrench"). When a flag becomes True, plays the Mario pipe
sound effect.
"""

import sys
import time
import os
import ntcore
import pygame

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# NetworkTables server (robot IP on FRC network is typically 10.TE.AM.2)
# Change this to your team's robot IP or "localhost" for simulation
ROBOT_IP = "10.18.91.2"

# Table and keys to watch — add more entries as needed
WATCHED_KEYS = {
    "SmartDashboard": ["Turret In Trench"],
}

# Path to the sound file (handles both normal run and PyInstaller --onefile)
_BASE_DIR = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
SOUND_FILE = os.path.join(_BASE_DIR, "mario_pipe.wav")

# Minimum seconds between replays of the same sound (debounce)
COOLDOWN_SECONDS = 2.0

# ---------------------------------------------------------------------------
# App
# ---------------------------------------------------------------------------


def main():
    # --- Audio setup ---
    pygame.mixer.init()

    if not os.path.exists(SOUND_FILE):
        print(f"ERROR: Sound file not found: {SOUND_FILE}")
        print("Place a 'mario_pipe.wav' file in the project folder.")
        sys.exit(1)

    pipe_sound = pygame.mixer.Sound(SOUND_FILE)
    print(f"Loaded sound: {SOUND_FILE}")

    # --- NetworkTables setup ---
    inst = ntcore.NetworkTableInstance.getDefault()
    inst.startClient4("FRCPipeMusic")
    inst.setServer(ROBOT_IP)
    print(f"Connecting to NetworkTables at {ROBOT_IP} ...")

    # Build subscribers for each watched key
    subscribers = {}  # (table_name, key) -> subscriber
    for table_name, keys in WATCHED_KEYS.items():
        table = inst.getTable(table_name)
        for key in keys:
            topic = table.getBooleanTopic(key)
            sub = topic.subscribe(False)
            subscribers[(table_name, key)] = sub
            print(f"  Watching {table_name}/{key}")

    # Track previous values and last-play times for debounce
    prev_values = {k: False for k in subscribers}
    last_play = {k: 0.0 for k in subscribers}

    print("\nListening... (Ctrl+C to quit)\n")

    try:
        while True:
            connected = inst.isConnected()

            for (table_name, key), sub in subscribers.items():
                value = sub.get()

                # Detect rising edge: was False, now True
                if value and not prev_values[(table_name, key)]:
                    now = time.time()
                    if now - last_play[(table_name, key)] >= COOLDOWN_SECONDS:
                        print(f"[TRIGGERED] {table_name}/{key} = True  "
                              f"{'(connected)' if connected else '(NOT connected)'}")
                        pipe_sound.play()
                        last_play[(table_name, key)] = now

                prev_values[(table_name, key)] = value

            time.sleep(0.05)  # 50 ms poll interval

    except KeyboardInterrupt:
        print("\nShutting down.")
    finally:
        inst.stopClient()
        pygame.mixer.quit()


if __name__ == "__main__":
    main()
