import tkinter as tk


class Overlay():
    def __init__(self, resolutionX, resolutionY, deadzoneOffset, deadzoneColour, deadzoneWidth, mouseIndicatorColour, mouseIndicatorWidth):

        self.resolutionX = resolutionX
        self.resolutionY = resolutionY
        self.deadzoneOffset = deadzoneOffset
        self.deadzoneColour = deadzoneColour
        self.deadzoneWidth = deadzoneWidth
        self.mouseIndicatorColour = mouseIndicatorColour
        self.mouseIndicatorWidth = mouseIndicatorWidth
        self.mouseIndicatorOffset = mouseIndicatorWidth/2

        self.root = None
        self.canvas = None
        self.whiteRect = None
        self.mouseIndicator = None
        self.leftOffset = None
        self.rightOffset = None
        self.hidden = False
        
       
    def createNewOverlay(self):
        self.root = tk.Tk()
        self.root.title("Overlay Mouse Steering")

        self.root.attributes("-alpha", 1)
        self.root.configure(bg='white')
        self.root.wm_attributes("-transparentcolor", "white")

        self.root.wm_attributes("-topmost", True)
        self.root.attributes("-fullscreen", True)
        self.canvas = tk.Canvas(self.root, width=self.resolutionX, height=self.resolutionY, bg='white', highlightthickness=0)
        self.canvas.pack(fill='both', expand=True)

        self.leftOffset = self.canvas.create_rectangle(self.resolutionX/2 - (self.resolutionX/2)*self.deadzoneOffset, 0, self.resolutionX/2 - (self.resolutionX/2)*self.deadzoneOffset + self.deadzoneWidth, self.resolutionY, fill=self.deadzoneColour, outline='')
        self.rightOffset = self.canvas.create_rectangle(self.resolutionX/2 + (self.resolutionX/2)*self.deadzoneOffset - self.deadzoneWidth, 0, self.resolutionX/2 + (self.resolutionX/2)*self.deadzoneOffset, self.resolutionY, fill=self.deadzoneColour, outline='')

        self.mouseIndicator = self.canvas.create_rectangle(0, 0, self.mouseIndicatorWidth, self.resolutionY, fill=self.mouseIndicatorColour, outline='')

        rect_size = 2
        self.whiteRect = self.canvas.create_rectangle(0, 0, rect_size, rect_size, fill="white", outline='')

        self.root.mainloop()

    def updateOverlay(self):
         self.root.destroy()
         self.createNewOverlay()
    
    def closeOverlay(self):
          self.root.destroy()

    def move(self, mousePositionX, mousePositionY):
            self.canvas.moveto(self.whiteRect, mousePositionX - 2, mousePositionY - 2)
            self.canvas.moveto(self.mouseIndicator, mousePositionX - self.mouseIndicatorOffset, 0)
    
    def hide(self):
        if self.hidden:
            self.canvas.itemconfig(self.leftOffset, fill=self.deadzoneColour)
            self.canvas.itemconfig(self.rightOffset, fill=self.deadzoneColour)
            self.canvas.itemconfig(self.mouseIndicator, fill=self.mouseIndicatorColour)
            self.hidden = False
        else:
            self.canvas.itemconfig(self.leftOffset, fill='white')
            self.canvas.itemconfig(self.rightOffset, fill='white')
            self.canvas.itemconfig(self.mouseIndicator, fill='white')
            self.hidden = True