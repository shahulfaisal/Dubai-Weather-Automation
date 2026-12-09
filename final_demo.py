
# Dubai Weather Report Automation
# Social Eagle - Batch 14
# Created by Shahul Hameed

import pyautogui
import time
import subprocess
import os
from datetime import datetime

# Enable emergency stop
pyautogui.FAILSAFE = True

# Add a delay between automation commands
pyautogui.PAUSE = 1

# Weather website
url = "https://www.accuweather.com/en/ae/dubai/323091/weather-forecast/323091"

# Create a folder to save reports
folder = r"C:\GenAi Program\Weather Reports"
os.makedirs(folder, exist_ok=True)

# Generate filename with date and time
date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = os.path.join(folder, f"Dubai_Weather_{date}.txt")

print("Starting Dubai Weather Automation...")

# Step 1: Open Chrome in a new window
print("Opening Google Chrome...")

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

if not os.path.exists(chrome):
    chrome = r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"

if not os.path.exists(chrome):
    print("Chrome installation not found.")
    raise SystemExit

subprocess.Popen([chrome, "--new-window", "about:blank"])

time.sleep(8)

# Step 2: Open a new tab
pyautogui.hotkey("ctrl", "t")

# Step 3: Open the weather website
pyautogui.hotkey("ctrl", "l")
pyautogui.write(url, interval=0.02)
pyautogui.press("enter")

# Wait for website to load
print("Loading Dubai weather website...")
time.sleep(15)

# Step 4: Copy website details
print("Copying weather information...")

pyautogui.press("escape")
pyautogui.hotkey("ctrl", "a")
pyautogui.hotkey("ctrl", "c")

time.sleep(2)

# Step 5: Open Notepad
print("Opening Notepad...")

subprocess.Popen("notepad.exe")
time.sleep(5)

# Create a blank document
pyautogui.hotkey("ctrl", "n")
time.sleep(2)

# Add report heading
pyautogui.write("DUBAI WEATHER REPORT\n")
pyautogui.write("====================\n\n")
pyautogui.write("Report Date: " + date + "\n\n")

# Paste copied weather information
pyautogui.hotkey("ctrl", "v")
time.sleep(2)

# Step 6: Save the weather report
print("Saving weather report...")

pyautogui.hotkey("ctrl", "shift", "s")
time.sleep(3)

pyautogui.hotkey("ctrl", "a")
pyautogui.write(filename, interval=0.03)
pyautogui.press("enter")

time.sleep(3)

# Verify that the report was saved
if not os.path.isfile(filename):
    print("Report was not saved. Please check Notepad.")
    raise SystemExit

# Return to Chrome
pyautogui.hotkey("alt", "tab")
time.sleep(2)

# Step 7: Close the weather tab
print("Closing weather tab...")
pyautogui.hotkey("ctrl", "w")

time.sleep(2)

# Step 8: Close the browser window
print("Closing Chrome...")
pyautogui.hotkey("alt", "f4")

# Step 9: Finish
print("\n================================")
print("AUTOMATION COMPLETED!")
print("================================")
print("Report saved at:")
print(filename)
