import pyautogui
import keyboard
import time

saved_position = None

press_key = 'h'

print("Press F8 to save mouse position.")
print(f"Press {press_key} to click saved position.")
print("Press ESC to quit.")

def save_position():
    global saved_position
    saved_position = pyautogui.position()
    print(f"Saved position: {saved_position}")

def click_saved_position():
    if saved_position is None:
        print("No position saved yet!")
        return

    # Save current mouse position
    current_position = pyautogui.position()

    # Small delay to avoid accidental double triggers
    time.sleep(0.05)

    # Move, click, move back
    pyautogui.moveTo(saved_position.x, saved_position.y)
    pyautogui.click(button='left')
    pyautogui.moveTo(current_position.x, current_position.y)

# Hotkeys
keyboard.add_hotkey("F8", save_position)
keyboard.add_hotkey(press_key, click_saved_position)

# Keep script running
keyboard.wait("esc")
