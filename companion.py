#!/usr/bin/env python3
"""
Dev Voice Companion for macOS
Monitors bedtime, posture, and wellness routines, speaking exclusively through
connected headphones with zero cloud tokens and 100% local operation.
"""

import os
import sys
import time
import random
import subprocess
from pathlib import Path
from datetime import datetime

COMPANION_DIR = Path(__file__).resolve().parent
AUDIO_DIR = COMPANION_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

# Default voice lines
VOICE_SCRIPTS = {
    # Sleep & Wind-down
    "winddown_11pm": "It is 11:00 PM. Time to wrap up your current task, save your changes, and prepare to power down.",
    "bedtime_1130pm": "It is 11:30 PM. Bedtime target reached. Please close your laptop lid and get some rest.",
    "overtime_late_1": "You are working past midnight. Don't build up sleep debt. Step away from the screen.",
    "overtime_late_2": "It is late. Your focus and code quality improve after sleep. Please close your laptop.",
    "overtime_late_3": "Late night alert. Your brain needs recovery time. Please call it a day.",

    # Daily Nutrition & Fuel
    "breakfast_check": "Good morning. Remember to eat a balanced breakfast to fuel your day.",
    "coffee_morning": "Mid-morning check. Step away from your desk, stretch, and grab a beverage.",
    "lunch_check": "It is 1:00 PM. Step away from the computer and take a proper lunch break.",
    "afternoon_coffee": "Afternoon break time. Rest your eyes and take a brief walk.",
    "dinner_check": "It is 8:00 PM. Time to step away from work and have dinner.",

    # Posture & Wellness
    "posture_check": "Posture check. Relax your shoulders, sit upright, and take a deep breath.",
    "water_check": "Hydration check. Take a sip of water to stay hydrated.",
    "eye_check": "Twenty twenty twenty rule. Look away from the screen at something in the distance for twenty seconds."
}

def are_headphones_active() -> bool:
    """
    STRICT HEADPHONE LOCK:
    Returns True ONLY if headphones, AirPods, or headset are actively receiving audio.
    If Mac built-in speakers or external monitor speakers are active, returns False.
    """
    try:
        out = subprocess.check_output(["system_profiler", "SPAudioDataType"], text=True)
        for dev in out.split("\n\n"):
            if "Default Output Device: Yes" in dev:
                dev_lower = dev.lower()
                if "speaker" in dev_lower and "headphone" not in dev_lower:
                    return False
                if any(k in dev_lower for k in [
                    "bluetooth", "headphone", "airpods", "beats",
                    "headset", "earphones", "earbuds", "buds"
                ]):
                    return True
                return False
        return False
    except Exception:
        return False

def play_audio(wav_path: Path):
    """Plays audio through macOS afplay ONLY if headphones are active."""
    if not are_headphones_active():
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Headphones not connected. Remaining silent.", flush=True)
        return
    if wav_path.is_file():
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Speaking via headphones: {wav_path.name}", flush=True)
        subprocess.run(["afplay", str(wav_path)])

def companion_speak(key: str):
    wav = AUDIO_DIR / f"{key}.wav"
    if wav.is_file():
        play_audio(wav)
    else:
        if are_headphones_active() and key in VOICE_SCRIPTS:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Speaking via macOS speech engine: {key}", flush=True)
            subprocess.run(["say", "-v", "Daniel", "-r", "190", VOICE_SCRIPTS[key]])

def monitor_loop():
    print("Dev Companion daemon started.", flush=True)
    print("Strict Headphone Lock enabled. Audio will only play when headphones are active.", flush=True)
    
    last_posture_hour = -1
    notified_today = set()
    last_overtime_time = 0

    while True:
        now = datetime.now()
        h, m = now.hour, now.minute
        date_str = now.strftime("%Y-%m-%d")

        def trigger_once(key, hour, minute):
            tag = f"{date_str}_{key}_{hour}"
            if h == hour and m >= minute and m <= minute + 5 and tag not in notified_today:
                companion_speak(key)
                notified_today.add(tag)

        # Meals & Hydration Schedule
        trigger_once("breakfast_check", 9, 0)
        trigger_once("coffee_morning", 10, 30)
        trigger_once("lunch_check", 13, 0)
        trigger_once("afternoon_coffee", 15, 45)
        trigger_once("dinner_check", 20, 0)

        # Bedtime & Wind-down
        trigger_once("winddown_11pm", 23, 0)
        trigger_once("bedtime_1130pm", 23, 30)

        # Late Night Escalation (every 15 min past 11:45 PM until 5 AM)
        if (h == 23 and m >= 45) or (0 <= h < 5):
            if time.time() - last_overtime_time > 900:
                choice = random.choice(["overtime_late_1", "overtime_late_2", "overtime_late_3"])
                companion_speak(choice)
                last_overtime_time = time.time()

        # Hourly Ergonomics & Eye Breaks (11 AM to 7 PM at minute :15)
        elif 11 <= h <= 19 and m == 15 and last_posture_hour != h:
            health_choice = random.choice(["posture_check", "water_check", "eye_check"])
            companion_speak(health_choice)
            last_posture_hour = h

        # Reset daily set at 5 AM
        if h == 5 and m == 0:
            notified_today.clear()

        time.sleep(30)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "test":
            companion_speak("bedtime_1130pm")
        elif cmd == "play" and len(sys.argv) > 2:
            companion_speak(sys.argv[2])
    else:
        monitor_loop()
