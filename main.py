import cv2
from cvzone.HandTrackingModule import HandDetector
import math
import time
import webbrowser

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = HandDetector(detectionCon=0.8)


class Button():
    def __init__(self, pos, text, size=[80, 80]):
        self.pos = pos
        self.size = size
        self.text = text
        self.hovered = False
        self.clicked = False

    def draw(self, img):
        x, y = self.pos
        w, h = self.size

        if self.clicked:
            color = (0, 255, 0)  # Green for click
        elif self.hovered:
            color = (128, 0, 128)  # Dark purple for hover
        else:
            color = (255, 0, 255)  # Default pink

        cv2.rectangle(img, (x, y), (x + w, y + h), color, cv2.FILLED)

        # Center text in button
        font = cv2.FONT_HERSHEY_DUPLEX
        text_size = cv2.getTextSize(self.text, font, 2, 2)[0]
        text_x = x + (w - text_size[0]) // 2
        text_y = y + (h + text_size[1]) // 2
        cv2.putText(img, self.text, (text_x, text_y), font, 2, (255, 255, 255), 2)
        return img


keyboard_layout = [
    "QWERTYUIOP",
    "ASDFGHJKL;",
    "ZXCVBNM,./",
]

buttons = []
gap = 10
start_x = 100
start_y = 100
button_size = [80, 80]

# Create normal letter buttons
y_position = start_y
for row in keyboard_layout:
    x_position = start_x
    for key in row:
        buttons.append(Button([x_position, y_position], key, size=button_size))
        x_position += button_size[0] + gap
    y_position += button_size[1] + gap

# Add Space, Enter, and Backspace buttons on the bottom row
special_buttons_y = y_position
space_button_width = (button_size[0] * 5) + (gap * 4)  # wider space bar

buttons.append(Button([start_x, special_buttons_y], "Space", size=[space_button_width, button_size[1]]))
buttons.append(Button([start_x + space_button_width + gap, special_buttons_y],
                      "Enter", size=[button_size[0] * 2, button_size[1]]))
buttons.append(Button([start_x + space_button_width + gap + (button_size[0] * 2) + gap, special_buttons_y],
                      "-->", size=[button_size[0] * 2, button_size[1]]))

final_text = ""

# Pinch hold timing variables
pinch_start_time = None
pinch_button = None
pinch_threshold = 35
hold_time_required = 0.3  # seconds

# Global cooldown timer after a click
last_click_time = 0
click_cooldown = 0.9  # seconds

try:
    while True:
        success, img = cap.read()
        if not success:
            break

        img = cv2.flip(img, 1)
        hands, img = detector.findHands(img, flipType=False)
        current_time = time.time()

        if hands:
            lmList = hands[0]['lmList']
            index_finger = lmList[8]
            middle_finger = lmList[12]
            distance = math.hypot(index_finger[0] - middle_finger[0], index_finger[1] - middle_finger[1])

            any_hover = False
            for button in buttons:
                x, y = button.pos
                w, h = button.size
                button.clicked = False

                if x < index_finger[0] < x + w and y < index_finger[1] < y + h:
                    button.hovered = True
                    any_hover = True

                    if distance < pinch_threshold:
                        if current_time - last_click_time >= click_cooldown:
                            if pinch_button != button:
                                pinch_start_time = current_time
                                pinch_button = button
                            else:
                                if current_time - pinch_start_time > hold_time_required:
                                    button.clicked = True
                                    if button.text == "Space":
                                        final_text += " "
                                    elif button.text == "Enter":
                                        query = final_text.strip().replace(' ', '+')
                                        if query:
                                            url = f"https://www.google.com/search?q={query}"
                                            webbrowser.open(url)
                                        final_text = ""
                                    elif button.text == "-->":
                                        final_text = final_text[:-1]
                                    else:
                                        final_text += button.text

                                    last_click_time = current_time
                                    pinch_start_time = None
                                    pinch_button = None
                else:
                    button.hovered = False

            if not any_hover:
                pinch_start_time = None
                pinch_button = None
        else:
            pinch_start_time = None
            pinch_button = None

        for button in buttons:
            img = button.draw(img)

        keyboard_bottom_y = buttons[-1].pos[1] + buttons[-1].size[1]
        box_x1 = start_x
        box_x2 = box_x1 + (button_size[0] + gap) * 10 - gap
        box_y1 = keyboard_bottom_y + 10
        box_y2 = box_y1 + 80

        cv2.rectangle(img, (box_x1, box_y1), (box_x2, box_y2), (255, 0, 255), cv2.FILLED)
        cv2.putText(img, final_text, (box_x1 + 20, box_y2 - 20), cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 4)

        cv2.imshow("Virtual Keyboard", img)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except KeyboardInterrupt:
    print("Program interrupted by user. Closing gracefully...")

finally:
    cap.release()
    cv2.destroyAllWindows()
