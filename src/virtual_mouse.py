import cv2
import mediapipe as mp
import pyautogui
import math
import time

# Webcam
cap = cv2.VideoCapture(0)

# Screen Resolution
screen_w, screen_h = pyautogui.size()

# MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# Mouse Smoothening
prev_x = 0
prev_y = 0
smoothening = 5

# Click Cooldown
last_click_time = 0
click_delay = 0.5

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            h, w, c = frame.shape

            # =========================
            # INDEX FINGER (8)
            # =========================
            index_tip = hand_landmarks.landmark[8]

            x = int(index_tip.x * w)
            y = int(index_tip.y * h)

            cv2.circle(frame, (x, y), 10, (0, 255, 0), -1)

            # Smooth Mouse Movement
            screen_x = screen_w * index_tip.x
            screen_y = screen_h * index_tip.y

            curr_x = prev_x + (screen_x - prev_x) / smoothening
            curr_y = prev_y + (screen_y - prev_y) / smoothening

            pyautogui.moveTo(curr_x, curr_y)

            prev_x = curr_x
            prev_y = curr_y

            # =========================
            # THUMB (4)
            # =========================
            thumb_tip = hand_landmarks.landmark[4]

            x1 = int(thumb_tip.x * w)
            y1 = int(thumb_tip.y * h)

            # =========================
            # LEFT CLICK
            # THUMB + INDEX
            # =========================
            x2 = int(index_tip.x * w)
            y2 = int(index_tip.y * h)

            distance_index = math.hypot(
                x2 - x1,
                y2 - y1
            )

            cv2.line(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"L:{int(distance_index)}",
                (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            current_time = time.time()

            if distance_index < 25:

                if current_time - last_click_time > click_delay:

                    pyautogui.click()

                    last_click_time = current_time

                    cv2.putText(
                        frame,
                        "LEFT CLICK",
                        (10, 80),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        2
                    )

            # =========================
            # RIGHT CLICK
            # THUMB + MIDDLE
            # =========================
            middle_tip = hand_landmarks.landmark[12]

            mx = int(middle_tip.x * w)
            my = int(middle_tip.y * h)

            distance_middle = math.hypot(
                mx - x1,
                my - y1
            )

            cv2.putText(
                frame,
                f"R:{int(distance_middle)}",
                (10, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 0, 0),
                2
            )

            if distance_middle < 25:

                if current_time - last_click_time > click_delay:

                    pyautogui.rightClick()

                    last_click_time = current_time

                    cv2.putText(
                        frame,
                        "RIGHT CLICK",
                        (10, 160),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (255, 0, 0),
                        2
                    )

    cv2.imshow(
        "NeuroControlAI - Virtual Mouse",
        frame
    )

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()