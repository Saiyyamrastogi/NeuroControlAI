import pyautogui


class MouseController:

    def __init__(self):

        self.screen_w, self.screen_h = pyautogui.size()

        self.prev_x = 0
        self.prev_y = 0

        self.smoothening = 5

    def move_mouse(self, hand_x, hand_y):

        screen_x = self.screen_w * hand_x
        screen_y = self.screen_h * hand_y

        curr_x = self.prev_x + (
            screen_x - self.prev_x
        ) / self.smoothening

        curr_y = self.prev_y + (
            screen_y - self.prev_y
        ) / self.smoothening

        pyautogui.moveTo(
            curr_x,
            curr_y
        )

        self.prev_x = curr_x
        self.prev_y = curr_y

    def left_click(self):

        pyautogui.click()

    def right_click(self):

        pyautogui.rightClick()

    def double_click(self):

        pyautogui.doubleClick()

    def scroll_up(self):

        pyautogui.scroll(100)

    def scroll_down(self):

        pyautogui.scroll(-100)

    def drag_start(self):

        pyautogui.mouseDown()

    def drag_stop(self):

        pyautogui.mouseUp()