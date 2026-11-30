# 🎧 Dev Voice Companion for macOS

> A 100% offline, zero-token personal developer guardian for macOS that speaks directly into your headphones to keep you healthy, well-fed, and off your computer at bedtime.

[![macOS](https://img.shields.io/badge/macOS-Sonoma%20%7C%20Sequoia-black?logo=apple)](https://apple.com)
[![Apple Silicon](https://img.shields.io/badge/Apple%20Silicon-M1%20%7C%20M2%20%7C%20M3%20%7C%20M4-orange)](https://apple.com)
[![Tokens](https://img.shields.io/badge/AI%20Tokens-Zero%20(100%25%20Offline)-brightgreen)](#)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

---

## ⚡️ Highlights

- **🔒 Strict Headphone Lock:** Queries macOS CoreAudio before emitting any sound. If you are using your Mac's built-in speakers or an external display, **it stays 100% silent**. It only speaks when AirPods, Bluetooth headphones, or wired headsets are active.
- **🪙 0 AI Tokens & 0 API Keys:** Uses pre-rendered high-fidelity audio files. No cloud API keys or external subscriptions required.
- **🍃 Virtually 0% CPU & Battery:** Simply checks the clock every 30 seconds and uses native macOS `afplay`.
- **🌙 Bedtime & Overtime Escalation:** Reminds you to wind down at 11:00 PM, tells you to sleep at 11:30 PM, and escalates reminders every 15 minutes if you stay up past midnight.
- **☕️ Fuel & Health Sentinel:** Reminds you to eat breakfast, grab morning coffee, step away for lunch, take an afternoon break, and stretch your spine.

---

## 📅 Daily Routine & Schedule

| Time | Routine | Audio Trigger |
| :--- | :--- | :--- |
| **09:00 AM** | 🍳 **Breakfast** | Reminds you to eat real food before starting heavy tasks. |
| **10:30 AM** | ☕️ **Morning Coffee** | Prompts a brief pause to grab coffee and stretch. |
| **01:00 PM** | 🥗 **Lunch** | Urges you to step away from the keyboard for a proper meal. |
| **03:45 PM** | ☕️ **Afternoon Pause** | Alerts you to the mid-afternoon focus slump. |
| **08:00 PM** | 🍽️ **Dinner** | Reminds you to log off and have dinner. |
| **11:00 PM** | 🌙 **Wind-down** | Advises closing tabs and saving work. |
| **11:30 PM** | 🛏️ **Bedtime Target** | Prompts closing the laptop lid for sleep. |
| **Midnight+**| 🚨 **Late Night Escalation** | Periodic nudges to avoid late-night fatigue. |
| **Hourly**   | 🧘 **Posture & Eye Break** | Periodic 20-20-20 eye strain and shoulder checks. |

---

## 🚀 Quickstart

### 1. Clone the repository
```bash
git clone https://github.com/hrlpavan/dev-mac-companion.git
cd dev-mac-companion
```

### 2. Test any audio line in your headphones
```bash
python3 fireship_companion.py play bedtime_1130pm
python3 fireship_companion.py play coffee_morning
python3 fireship_companion.py play lunch_check
```

### 3. Install as a background service (Autostarts on login)
```bash
./install.sh
```

To stop or uninstall anytime:
```bash
./uninstall.sh
```

---

## 🔒 How the Headphone Lock Works

Before playing any sound, the script queries macOS `system_profiler SPAudioDataType`.
```python
if "speaker" in device_name and "headphone" not in device_name:
    return  # 100% silent - never plays on speakers
```
If you unplug your headphones or put your AirPods into their case, the daemon mutes itself instantly so you never get interrupted in an office or quiet room.

---

## 🛠 Customization

Open `fireship_companion.py` to customize your schedule:
- **Change bedtime:** Edit `h == 23 and m >= 30` to your preferred target hour and minute.
- **Change meal times:** Edit the `trigger_once()` calls in `monitor_loop()`.
- **Add custom lines:** Add keys to the script dictionary. If local TTS or macOS `say` is configured, it speaks custom reminders automatically.

---

## 📄 License

MIT License. Designed for developers who need gentle reminders to stay healthy and rest.
