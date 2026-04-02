import pyautogui, time
time.sleep (3)
f = open ("x.txt", "r")
for x in f:
    pyautogui. typewrite(x)