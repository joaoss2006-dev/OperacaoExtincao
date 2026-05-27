

morto = False


class Morto:

    def FicaMorto(self):
        global morto
        morto = True

    def FicaVivo(self):
        global morto
        morto = False

    def PassaEstado(self):
        global morto
        return morto
    
    