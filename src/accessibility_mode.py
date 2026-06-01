import cv2
from hand_tracker import HandTracker
from gesture_detector import GestureDetector

cap = cv2.VideoCapture(0)

tracker = HandTracker()
gesture = GestureDetector()

message = "Waiting..."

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

        fingers = gesture.fingers_up(landmarks)

        # Open Palm
        if fingers == [1, 1, 1, 1, 1]:
            message = "STOP"

        # Victory Sign
        elif fingers == [0, 1, 1, 0, 0]:
            message = "HELP"

        # Fist
        elif fingers == [0, 0, 0, 0, 0]:
            message = "NO"

        # Thumb Up
        elif fingers == [1, 0, 0, 0, 0]:
            message = "YES"

    cv2.rectangle(
        frame,
        (10, 10),
        (500, 80),
        (0, 0, 0),
        -1
    )

    cv2.putText(
        frame,
        f"Message: {message}",
        (20, 55),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow(
        "Accessibility Mode",
        frame
    )

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
