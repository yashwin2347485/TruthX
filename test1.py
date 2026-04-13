import pyautogui
import pyperclip
import time

print("Copy your code...")
print("Place cursor...")
print("Typing starts in 5 seconds...")

time.sleep(5)

text = pyperclip.paste()

skip_next_closing = False

for char in text:
    if char == "{":
        pyautogui.write("{")
        skip_next_closing = True
        time.sleep(0.15)   # wait for editor to auto-create }
    
    elif char == "}" and skip_next_closing:
        skip_next_closing = False
        continue   # skip this } because editor already added it
    
    elif char == "\n":
        pyautogui.press("enter")
        time.sleep(0.1)
    
    elif char == "\t":
        pyautogui.press("tab")
    
    elif char == "\r":
        continue
    
    else:
        pyautogui.write(char)
        time.sleep(0.003)

print("Done.")