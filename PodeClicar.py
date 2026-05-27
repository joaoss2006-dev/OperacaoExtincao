

contadorClicks = 0.1

class PodeClick:

    def PdClicar(self):
        global contadorClicks
        if(contadorClicks > 0):
            return False
        contadorClicks = 0.1
        return True
    
    def DiminuiContador(self, delta):
        global contadorClicks
        contadorClicks -= delta

    def RetornaParaTeste(self):
        global contadorClicks
        if(contadorClicks > 0):
            return False
        return True
    