# 🖐️ Virtual Keypad — Gesture-Controlled Keyboard

> A real-time virtual keyboard controlled using hand gestures and computer vision — no physical keyboard required.

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python\&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-red?style=for-the-badge\&logo=opencv\&logoColor=white)
![cvzone](https://img.shields.io/badge/cvzone-Hand%20Tracking-orange?style=for-the-badge)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Landmarks-4285F4?style=for-the-badge\&logo=google\&logoColor=white)

</p>

---

## 📌 Overview

**Virtual Keypad** is a computer-vision-based virtual keyboard that allows users to type using **hand gestures captured through a webcam**.

Instead of physically pressing keys, the application detects the user's hand, tracks finger landmarks in real time, and converts specific gestures into keyboard interactions.

The project uses **OpenCV** for real-time camera processing and **cvzone's HandTrackingModule** for hand landmark detection.

The application provides a visual keyboard interface where:

* ☝️ The index finger is used to navigate over keys.
* 🤏 A pinch gesture between the index and middle finger is used to select a key.
* ⌨️ Selected characters are displayed on the virtual keyboard.
* ␣ A dedicated Space button inserts spaces.
* ↵ Enter submits the typed query.
* ⌫ The backspace button removes the last character.
* 🌐 Pressing Enter opens the corresponding Google search.

---

## 🎯 Problem Statement

Traditional keyboard interfaces require physical interaction with hardware.

This project explores an alternative interaction model using **computer vision and gesture recognition**, demonstrating how a webcam can be used as an input device.

The goal is to build a simple, interactive human-computer interface where hand movements are translated into keyboard actions in real time.

---

## ✨ Features

### 🖐️ Real-Time Hand Tracking

The application continuously processes webcam frames and detects hand landmarks using `cvzone.HandTrackingModule`.

### 🎯 Finger-Based Key Selection

The position of the index fingertip is used to determine which virtual key the user is currently hovering over.

### 🤏 Pinch-to-Click Interaction

The distance between the index and middle fingertips is calculated to detect a pinch gesture.

A pinch is considered a selection when the distance falls below a predefined threshold.

### ⌨️ Virtual QWERTY Keyboard

The interface contains:

* Alphabetic keys
* Space
* Enter
* Backspace

### ⏱️ Gesture Stabilization

The application uses:

* Pinch hold duration
* Click cooldown
* Current pinch button tracking

to reduce accidental repeated key selections.

### 🔎 Google Search Integration

When the user selects **Enter**, the typed text is converted into a Google search URL and opened automatically in the default browser.

### 🎨 Visual Feedback

Keys visually respond to interaction:

* Default state
* Hover state
* Clicked state

This provides immediate feedback to the user.

---

## 🧠 How It Works

The application follows a simple computer-vision pipeline:

```text
                 Webcam
                    │
                    ▼
          Capture Video Frame
                    │
                    ▼
          OpenCV Frame Processing
                    │
                    ▼
       Hand Landmark Detection
          (cvzone / MediaPipe)
                    │
                    ▼
          Detect Finger Positions
                    │
                    ▼
       Calculate Index-Middle
           Finger Distance
                    │
                    ▼
            Pinch Detection
                    │
                    ▼
        Detect Virtual Key
                    │
                    ▼
             Key Selection
                    │
                    ▼
          Update Typed Text
                    │
                    ▼
       Enter → Google Search
```

---

## 🔬 Gesture Detection Logic

The application tracks the landmarks of the index and middle fingers.

The Euclidean distance between their coordinates is calculated:

```text
distance = √((x₁ - x₂)² + (y₁ - y₂)²)
```

When the distance becomes smaller than the configured pinch threshold, the application interprets the gesture as a potential click.

The project additionally uses a short hold duration and cooldown period to prevent repeated accidental selections.

---

## 🛠️ Tech Stack

| Technology      | Purpose                                                |
| --------------- | ------------------------------------------------------ |
| **Python**      | Core application logic                                 |
| **OpenCV**      | Webcam capture and image processing                    |
| **cvzone**      | Simplified computer-vision and hand-tracking utilities |
| **MediaPipe**   | Hand landmark detection through cvzone                 |
| **Webbrowser**  | Opens Google search results                            |
| **Math / Time** | Gesture distance and timing calculations               |

---

## 📂 Project Structure

```text
virtual-keypad/
│
├── main.py              # Main application
├── new.py               # Alternative implementation
├── .gitignore
│
└── .idea/               # IDE configuration
```

### `main.py`

Contains the primary implementation of:

* Webcam initialization
* Hand detection
* Virtual keyboard generation
* Gesture detection
* Button interaction
* Text handling
* Google search integration

### `new.py`

Contains an alternative implementation of the same virtual keypad interaction logic.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/devashreep22/virtual-keypad.git
```

### 2. Navigate into the project

```bash
cd virtual-keypad
```

### 3. Create a virtual environment

#### Windows

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install opencv-python cvzone mediapipe
```

---

## ▶️ Running the Application

Run:

```bash
python main.py
```

Your webcam should open and display the virtual keyboard.

Move your hand in front of the camera and position your **index finger over a key**.

Perform a **pinch gesture between your index and middle finger** to select the key.

Press:

```text
Q
```

to exit the application.

---

## 🎮 Controls

| Gesture / Action               | Result                      |
| ------------------------------ | --------------------------- |
| ☝️ Move index finger           | Hover over a key            |
| 🤏 Pinch index + middle finger | Select key                  |
| `Space`                        | Insert a space              |
| `Enter`                        | Search typed text on Google |
| `-->`                          | Delete the last character   |
| `Q`                            | Exit application            |

---

## ⚙️ Important Configuration

The application contains several parameters that control interaction behavior.

### Hand Detection Confidence

```python
detector = HandDetector(detectionCon=0.8)
```

This controls the confidence threshold used for hand detection.

### Pinch Threshold

```python
pinch_threshold = 35
```

This determines the maximum distance between the index and middle fingertips for a pinch gesture.

### Hold Duration

```python
hold_time_required = 0.3
```

This prevents a brief accidental pinch from immediately triggering a key.

### Click Cooldown

```python
click_cooldown = 0.9
```

This prevents repeated clicks from being registered too quickly.

---

## 🧪 Technical Concepts Demonstrated

This project demonstrates practical concepts in:

* Computer Vision
* Hand Landmark Detection
* Gesture Recognition
* Real-Time Video Processing
* Human-Computer Interaction (HCI)
* Euclidean Distance
* Event Detection
* State-Based UI Interaction
* Webcam Processing
* Python Object-Oriented Programming

---

## 🚧 Current Limitations

The current implementation is intentionally lightweight and has some limitations:

* Requires a webcam.
* Works with a single detected hand.
* Keyboard layout is statically defined.
* Input is displayed within the OpenCV interface rather than being sent to the operating system as native keyboard events.
* Google Search is the primary action associated with Enter.
* Performance depends on lighting, camera quality, and hand visibility.

---

## 🚀 Future Improvements

Possible improvements include:

* [ ] Add lowercase / uppercase switching
* [ ] Add numbers and additional symbols
* [ ] Add Shift and Caps Lock functionality
* [ ] Add configurable keyboard layouts
* [ ] Improve gesture recognition robustness
* [ ] Support multiple hand interactions
* [ ] Add text-to-speech output
* [ ] Add native keyboard input using `pynput`
* [ ] Add a modern GUI instead of the OpenCV window
* [ ] Improve low-light hand detection
* [ ] Add gesture-based mouse controls
* [ ] Package the application as a standalone desktop executable

---

## 🔮 Future Vision

The long-term goal of the project is to explore **gesture-based human-computer interaction** beyond a virtual keyboard.

The same hand-tracking pipeline could be extended into a complete gesture-controlled interface supporting:

```text
Virtual Keyboard
       │
       ├── Mouse Control
       │
       ├── Media Controls
       │
       ├── Presentation Controls
       │
       ├── Gesture-Based Navigation
       │
       └── Accessibility Interfaces
```

---

## 📸 Demo

> Add a GIF or screenshot of the virtual keyboard here.

```text
assets/
├── demo.gif
├── virtual-keyboard.png
└── gesture-detection.png
```

Once you record a demo, replace this section with:

```markdown
![Virtual Keypad Demo](assets/demo.gif)
```

A **10–15 second GIF showing the hand moving over the keyboard and performing a pinch to type** would make this repository considerably stronger visually.

---

## 📚 Learning Outcomes

Through this project, I explored how computer vision can be used to build alternative human-computer interaction systems.

Key learning outcomes include:

* Working with real-time webcam streams
* Understanding hand landmarks
* Implementing gesture-based interaction
* Using distance-based gesture detection
* Managing interaction timing and cooldowns
* Designing interactive elements with OpenCV
* Structuring Python logic around reusable classes

---

## 👩‍💻 Author

**Devashree Pathak**

B.Tech — Artificial Intelligence & Data Science

* GitHub: [@devashreep22](https://github.com/devashreep22)
* LinkedIn: [Devashree Pathak](https://www.linkedin.com/in/devashree-pathak-2b4381339/)
* LeetCode: [devashreepathak](https://leetcode.com/u/devashreepathak/)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

---

<p align="center">

**Built with Python, OpenCV & Computer Vision 🖐️**

</p>
