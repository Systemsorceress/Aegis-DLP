import pytesseract
import cv2
import pyautogui
import numpy as np

def capture_screen():
    img = pyautogui.screenshot()
    frame = np.array(img)
    return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

def extract_text(img):
    return pytesseract.image_to_string(img)

if __name__ == "__main__":
    img = capture_screen()
    text = extract_text(img)

    print("[OCR OUTPUT]")
    print(text)
