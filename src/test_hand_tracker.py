import cv2

from hand_tracker import HandTracker

cap = cv2.VideoCapture(0)

tracker = HandTracker()

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    results = tracker.find_hands(frame)

    tracker.draw_hands(
        frame,
        results
    )

    cv2.imshow(
        "Hand Tracker Test",
        frame
    )

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()