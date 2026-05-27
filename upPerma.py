from PPlay.sprite import*

upPerma = []

class perma:

    def CriaUpPerma(self, pos):
        global upPerma
        upPerma.append(Sprite("assets/UpPermanente.png", 1))
        upPerma[0].set_position(pos[0] - upPerma[0].width/2, pos[1] - upPerma[0].height/2)

    def PassaUpPerma(self):
        global upPerma
        return upPerma
    
    def DeletaUpPerma(self):
        global upPerma
        upPerma = []