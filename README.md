# Gesture Particle System

Gesture Particle System is a real-time interactive visual application built with **Python**, **MediaPipe**, and **Pygame**.
It uses **hand gesture recognition** via webcam input to control particle-based text and symbol formations.

Practically speaking, this project lets you communicate without saying a word:
you can greet people, express affection to your crush with a heart or an “I LOVE YOU”, or simply be annoying in a harmless way by flipping your middle finger at a friend using gestures alone.

Beyond the jokes, the project focuses on visual clarity, lightweight performance, and deterministic gesture logic rather than complex machine learning pipelines.
This repository is **open for contributions**, whether you want to improve gesture stability, add new visual effects, or just make it more fun.

---

## Features

- Real-time hand gesture detection using MediaPipe
- Particle system with smooth motion and simple physics
- Gesture-based shape switching (text and heart)
- Heartbeat animation for heart gesture
- Embedded webcam (facecam) preview
- Runs fully on CPU (no GPU required)

---

## Supported Gestures

| Gesture          | Description       | Output                            |
| ---------------- | ----------------- | --------------------------------- |
| ☝️               | Index finger only | `Hi`                              |
| 🖐️               | Open palm         | Heart shape (heartbeat animation) |
| 🤟               | Index + pinky     | `I LOVE YOU`                      |
| 🖕               | Middle finger     | `F*ck You`                        |
| No hand detected | Idle              | Free-floating particles           |

---

## How It Works

1. Webcam captures frames in real time
2. MediaPipe detects hand landmarks
3. Gestures are identified using rule-based logic
4. Each gesture switches the system state
5. Particles move toward predefined target shapes
6. The heart gesture applies a sinus-based scale animation to simulate a heartbeat

---

## Running the Project

```bash
python gesture_particles.py
```

### Requirements

- Python 3.9 – 3.10 (recommended)
- Active webcam
- Adequate lighting for reliable hand detection

---

## Project Structure

```
gesture-particle-system/
│
├── gesture_particles.py
├── README.md
└── requirements.txt
```

---

## Technical Notes

- Gesture detection is rule-based (no gesture classification model)
- Particles do not follow hand position; gestures only act as state triggers
- The heart shape is generated using a parametric curve (outline-based)
- Font rendering falls back to default PIL font if `arial.ttf` is unavailable

---

## Possible Improvements

- Gesture smoothing to reduce flickering
- Visual glow or bloom effects
- Idle animations with noise-based motion
- Multi-hand support
- GPU-based particle rendering

---

## Install Dependecies

- pip install -r requirements.txt
