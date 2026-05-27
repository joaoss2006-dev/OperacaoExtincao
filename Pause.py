
pause = False

class Pause:

    def Pausa(self):
        global pause
        pause = True

    def Despausa(self):
        global pause
        pause = False

    def PassaPause(self):
        global pause
        return pause