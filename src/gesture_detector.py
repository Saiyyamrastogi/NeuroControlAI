import math


class GestureDetector:

    def __init__(self):
        pass

    # Distance between two landmarks
    def distance(self, landmark1, landmark2, w, h):

        x1 = int(landmark1.x * w)
        y1 = int(landmark1.y * h)

        x2 = int(landmark2.x * w)
        y2 = int(landmark2.y * h)

        return math.hypot(x2 - x1, y2 - y1)

    # Check which fingers are up
    def fingers_up(self, landmarks):

        fingers = []

        # Thumb
        if landmarks[4].x > landmarks[3].x:
            fingers.append(1)
        else:
            fingers.append(0)

        # Index
        if landmarks[8].y < landmarks[6].y:
            fingers.append(1)
        else:
            fingers.append(0)

        # Middle
        if landmarks[12].y < landmarks[10].y:
            fingers.append(1)
        else:
            fingers.append(0)

        # Ring
        if landmarks[16].y < landmarks[14].y:
            fingers.append(1)
        else:
            fingers.append(0)

        # Pinky
        if landmarks[20].y < landmarks[18].y:
            fingers.append(1)
        else:
            fingers.append(0)

        return fingers

    # Left Click Gesture
    def left_click(self, landmarks, w, h):

        dist = self.distance(
            landmarks[4],
            landmarks[8],
            w,
            h
        )

        return dist < 25

    # Right Click Gesture
    def right_click(self, landmarks, w, h):

        dist = self.distance(
            landmarks[4],
            landmarks[12],
            w,
            h
        )

        return dist < 25

    # Double Click Gesture
    def double_click(self, landmarks, w, h):

        dist = self.distance(
            landmarks[4],
            landmarks[16],
            w,
            h
        )

        return dist < 25

    # Drag Gesture
    def drag(self, landmarks, w, h):

        dist = self.distance(
            landmarks[4],
            landmarks[8],
            w,
            h
        )

        return dist < 15

    # Scroll Mode
    def scroll_mode(self, landmarks):

        fingers = self.fingers_up(landmarks)

        # Index + Middle only
        if fingers == [0, 1, 1, 0, 0]:
            return True

        return False