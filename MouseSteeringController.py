import vgamepad as vgame

class gamepad():
    def __init__(self, resolutionX, deadzoneOffset):
        self.resolutionX = resolutionX
        self.deadzoneOffset = deadzoneOffset
        self.leftSteering = (resolutionX/2) - (resolutionX/2) * deadzoneOffset
        self.rightSteering = (resolutionX/2) + (resolutionX/2) * deadzoneOffset
        self.pausing = False
        self.controller = vgame.VX360Gamepad()

    def pause(self):
        if self.pausing:
            self.pausing = False
        else:
            self.controller.left_joystick_float(0.0, 0.0)
            self.controller.update()
            self.pausing = True

    def update(self, mousePositionX):
        if (self.pausing != True):
            if (mousePositionX < self.leftSteering):
                self.controller.left_joystick_float(-((self.leftSteering - mousePositionX) / self.leftSteering), 0.0)
            elif(mousePositionX > self.rightSteering):
                self.controller.left_joystick_float((mousePositionX - self.rightSteering) / (self.resolutionX - self.rightSteering), 0.0)
            else:
                self.controller.left_joystick_float(0.0, 0.0)
            self.controller.update()
