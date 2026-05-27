from PPlay.sprite import*


class vida:
    
    def PassaVida(self, vida, maxVida):
        quanto = (((maxVida -vida) * 67)/maxVida)+1
        img = f"assets/VidaPlayer/{int(quanto)}.png"
        desVida = Sprite(img, 1)
        desVida.set_position(890, 11)
        return desVida