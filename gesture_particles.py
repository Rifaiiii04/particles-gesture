import cv2
import mediapipe as mp
import pygame
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import math
import random

WIDTH, HEIGHT = 900, 600
PARTICLE_COUNT = 800
PARTICLE_COLOR = (255, 105, 180)
FONT_SIZE = 120
BG_COLOR = (10, 10, 10)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gesture Particle System")
clock = pygame.time.Clock()

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

class Particle:
    def __init__(self):
        self.pos = np.array([
            random.uniform(0, WIDTH),
            random.uniform(0, HEIGHT)
        ], dtype=float)
        self.vel = np.random.randn(2)
        self.target = None

    def update(self):
        if self.target is not None:
            direction = self.target - self.pos
            self.vel += direction * 0.01
            self.vel *= 0.85
        else:
            self.vel += np.random.randn(2) * 0.05
            self.vel *= 0.98

        self.pos += self.vel
        self.pos[0] %= WIDTH
        self.pos[1] %= HEIGHT

    def draw(self):
        pygame.draw.circle(
            screen,
            PARTICLE_COLOR,
            self.pos.astype(int),
            2
        )

particles = [Particle() for _ in range(PARTICLE_COUNT)]

def text_to_points(text):
    img = Image.new("L", (WIDTH, HEIGHT), 0)
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", FONT_SIZE)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]

    draw.text(
        ((WIDTH - w) / 2, (HEIGHT - h) / 2),
        text,
        fill=255,
        font=font
    )

    pixels = np.array(img)
    ys, xs = np.where(pixels > 128)
    coords = list(zip(xs, ys))
    random.shuffle(coords)

    return coords[:PARTICLE_COUNT]

def heart_points(scale=15):
    coords = []
    for t in np.linspace(0, 2 * math.pi, PARTICLE_COUNT):
        x = 16 * math.sin(t) ** 3
        y = (
            13 * math.cos(t)
            - 5 * math.cos(2 * t)
            - 2 * math.cos(3 * t)
            - math.cos(4 * t)
        )
        coords.append((
            WIDTH // 2 + x * scale,
            HEIGHT // 2 - y * scale
        ))
    return coords

def detect_gesture(hand_landmarks):
    tips = [8, 12, 16, 20]
    fingers = []

    for tip in tips:
        fingers.append(
            hand_landmarks.landmark[tip].y <
            hand_landmarks.landmark[tip - 2].y
        )

    if fingers == [True, False, False, True]:
        return "ILY"
    if fingers == [False, True, False, False]:
        return "FUCK"
    if fingers == [True, False, False, False]:
        return "HI"
    if all(fingers):
        return "HEART"

    return "IDLE"

current_mode = "IDLE"
targets = None
heartbeat_phase = 0.0

running = True
while running:
    clock.tick(60)
    screen.fill(BG_COLOR)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ret, frame = cap.read()
    if ret:
        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        if result.multi_hand_landmarks:
            hand = result.multi_hand_landmarks[0]
            gesture = detect_gesture(hand)
        else:
            gesture = "IDLE"

        if gesture != current_mode:
            current_mode = gesture

            if current_mode == "HI":
                targets = text_to_points("Hi")
            elif current_mode == "HEART":
                targets = heart_points()
            elif current_mode == "ILY":
                targets = text_to_points("I LOVE YOU")
            elif current_mode == "FUCK":
                targets = text_to_points("F*ck You")
            else:
                targets = None

            for i, p in enumerate(particles):
                p.target = (
                    np.array(targets[i])
                    if targets and i < len(targets)
                    else None
                )

        face = cv2.resize(frame, (200, 150))
        face = cv2.cvtColor(face, cv2.COLOR_BGR2RGB)
        face_surface = pygame.surfarray.make_surface(np.rot90(face))
        screen.blit(face_surface, (10, 10))

    if current_mode == "HEART":
        heartbeat_phase += 0.1
        scale = 15 + math.sin(heartbeat_phase) * 2
        targets = heart_points(scale)

        for i, p in enumerate(particles):
            if i < len(targets):
                p.target = np.array(targets[i])

    for p in particles:
        p.update()
        p.draw()

    pygame.display.flip()

cap.release()
pygame.quit()
