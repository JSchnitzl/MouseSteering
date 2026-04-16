import MouseSteeringOverlay as mso
import MouseSteeringController as msc
import time
import json
from pynput import keyboard
import threading
import pyautogui

def loadSettings():
    with open("C:\\Users\jansc\Desktop\Jupyter\MouseSteeringFolder\MouseSteeringSettings.json", "r") as file:
        return json.load(file)

def createController(resolutionX, deadzoneOffset):
    return(msc.gamepad(resolutionX, deadzoneOffset))

class MouseSteering():
    def __init__(self):
        self.run = True
        self.settings = loadSettings()
        self.hideButton = self.settings["Keybinds"]["Ausblenden"]
        self.stopButton = self.settings["Keybinds"]["Stoppen"]
        self.controller = createController(int(self.settings["Resolution"]["x"]), float(self.settings["Deadzone"]["Offset"]))
        self.overlay = mso.Overlay(int(self.settings["Resolution"]["x"]), int(self.settings["Resolution"]["y"]), float(self.settings["Deadzone"]["Offset"]), self.settings["Deadzone"]["Farbe"], int(self.settings["Deadzone"]["Breite"]), self.settings["MouseIndicator"]["Farbe"], int(self.settings["MouseIndicator"]["Breite"]))
        self.overlayThread = threading.Thread(target=self.overlay.createNewOverlay).start()
        self.keyboardListener = keyboard.Listener(on_press=self.onPress).start()
        self.gameLoop()

    def onPress(self, key):
        if hasattr(key, "char") and key.char == self.stopButton:
            self.run = False
            self.overlay.closeOverlay()
            self.keyboardListener.stop()
            self.overlayThread.stop()
        elif hasattr(key, "char") and key.char == self.hideButton:
            self.controller.pause()
            self.overlay.hide()

    def gameLoop(self):
        nextTime = time.time() + 0.001
        while self.run:
            time.sleep(max(0, nextTime - time.time()))
            nextTime = time.time() + 0.001
            
            mousePosition = pyautogui.position()
            mousePositionX = mousePosition[0]
            mousePositionY = mousePosition[1]

            self.overlay.move(mousePositionX, mousePositionY)
            self.controller.update(mousePositionX)

mousesteering = MouseSteering()