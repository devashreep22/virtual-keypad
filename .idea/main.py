import cv2
from cvzone.HandTrackingModule import HandDetector
import math

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = HandDetector(detectionCon=0.8)

# Button class
class Button():
    def __init__(self, pos, text, size=[100, 100]):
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
            color = (255, 0, 255)  # Default color

        cv2.rectangle(img, (x, y), (x + w, y + h), color, cv2.FILLED)
        cv2.putText(img, self.text, (x + 25, y + 65), cv2.FONT_HERSHEY_DUPLEX, 2, (255, 255, 255), 2)
        return img

# Keyboard Layout
keyboard_layout = [
    "QWERTYUIOP",
    "ASDFGHJKL;",
    "ZXCVBNM,./",
]

buttons = []
gap = 20
y_position = 100

for row_index, row in enumerate(keyboard_layout):
    x_position = 100
    for key in row:
        buttons.append(Button([x_position, y_position], key))
        x_position += 100 + gap
    y_position += 100 + gap

while True:
    success, img = cap.read()
    if not success:
        break

    hands, img = detector.findHands(img, flipType=False)

    if hands:
        lmList = hands[0]['lmList']
        index_finger = lmList[8]
        middle_finger = lmList[12]

        for button in buttons:
            x, y = button.pos
            w, h = button.size

            # Reset click
            button.clicked = False

            # Check if index finger is over the button
            if x < index_finger[0] < x + w and y < index_finger[1] < y + h:
                button.hovered = True

                # Calculate distance between index and middle fingers
                distance = math.hypot(index_finger[0] - middle_finger[0],
                                      index_finger[1] - middle_finger[1])

                if distance < 40:
                    button.clicked = True  # Treat as a click
                    print(f"Clicked: {button.text}")
            else:
                button.hovered = False

    # Draw all buttons
    for button in buttons:
        img = button.draw(img)

    cv2.imshow("Virtual Keyboard", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
