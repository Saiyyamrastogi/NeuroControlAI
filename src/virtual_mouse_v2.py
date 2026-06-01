import cv2
import time

from hand_tracker import HandTracker
from gesture_detector import GestureDetector
from mouse_controller import MouseController


cap = cv2.VideoCapture(0)

tracker = HandTracker()
gesture = GestureDetector()
mouse = MouseController()

last_action_time = 0
action_delay = 0.5

prev_scroll_y = 0

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    results = tracker.find_hands(frame)

    tracker.draw_hands(frame, results)

    if results.multi_hand_landmarks:

        hand = results.multi_hand_landmarks[0]

        landmarks = hand.landmark

        h, w, c = frame.shape

        current_time = time.time()

        fingers = gesture.fingers_up(landmarks)

        # =========================
        # SCROLL MODE
        # Index + Middle Up
        # =========================

        if fingers == [0, 1, 1, 0, 0]:

            cv2.putText(
                frame,
                "SCROLL MODE",
                (10, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 0, 0),
                2
            )

            middle_tip = landmarks[12]

            scroll_y = int(middle_tip.y * h)

            diff = prev_scroll_y - scroll_y

            if abs(diff) > 15:

                if diff > 0:
                    mouse.scroll_up()
                else:
                    mouse.scroll_down()

            prev_scroll_y = scroll_y

        else:

            # =========================
            # CURSOR MOVE
            # =========================

            index_tip = landmarks[8]

            mouse.move_mouse(
                index_tip.x,
                index_tip.y
            )

            cv2.putText(
                frame,
                "MOVE MODE",
                (10, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        # =========================
        # LEFT CLICK
        # =========================

        if gesture.left_click(landmarks, w, h):

            if current_time - last_action_time > action_delay:

                mouse.left_click()

                last_action_time = current_time

        # =========================
        # RIGHT CLICK
        # =========================

        if gesture.right_click(landmarks, w, h):

            if current_time - last_action_time > action_delay:

                mouse.right_click()

                last_action_time = current_time

        # =========================
        # DOUBLE CLICK
        # =========================

        if gesture.double_click(landmarks, w, h):

            if current_time - last_action_time > action_delay:

                mouse.double_click()

                last_action_time = current_time

                cv2.putText(
                    frame,
                    "DOUBLE CLICK",
                    (10, 100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    2
                )

    cv2.imshow(
        "NeuroControlAI V2",
        frame
    )

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()