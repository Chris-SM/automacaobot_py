import pyautogui
import time

#abrir google

pyautogui.hotkey('shift',"win","1")
time.sleep(0.5)
pyautogui.write("http://127.0.0.1:5500/")
time.sleep(0.5)
pyautogui.press('enter')
pyautogui.click(x=957, y=415)
pyautogui.write('Abmolado Daora ')
# pyautogui.moveTo(x=957, y=515)
pyautogui.press('tab')
pyautogui.write('Abmolado@gmail.com')
pyautogui.press('tab')
pyautogui.write('SenhaMuitoSegura')
pyautogui.press('tab')
pyautogui.press('down')
pyautogui.press('tab')
pyautogui.press('enter')
