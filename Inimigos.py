from PPlay.sprite import*
from PPlay.collision import*
from PPlay.animation import*
from math import sqrt
from Pause import Pause
from Bala import Bala
from Gameplay import Player
from Morto import Morto
from upPerma import perma
import random


inimigos_ = []
contador_inimigos = 0
contador = 3

rodou = False
qualTemUpPermanente = -1
contMorte = 0

pause = False

quantosPrecisaCriar = -1

esperatiroBossFinalGelo = 0

contadorBossAreia = 5
contadorZonaAntesAtaque = 1.5
tempoDesaparecerAreia = 1.5
zonaAtaqueAreia = []

tirosInimigos = []
zonaAntesAtaque = []
velBala = 300

esperatiro = 1
esperatiroBoss = 0.75


class inim:
    def __init__(self, inim, vida, dano, tipo, esprTiro, random, tempoAnim):
        self.inim = inim
        self.vida = vida
        self.dano = dano
        self.tipo = tipo
        self.esprTiro = esprTiro
        self.random = random
        self.tempoAnim = tempoAnim


class Inimigos_:
    
    def Distancia(self, x1, y1, x2, y2):
        distancia = sqrt(abs(x2 - x1)**2 + abs(y2 - y1)**2)
        return distancia
    
    def AnimandoInimigos(self, delta):
        global inimigos_
        for inimigo in inimigos_:
            if inimigo.tempoAnim <= 0:
                if inimigo.inim.get_curr_frame() >= 4:
                    inimigo.inim.set_curr_frame(0)
                else:
                    inimigo.inim.set_curr_frame(inimigo.inim.get_curr_frame() + 1)
                inimigo.tempoAnim = 0.2
            inimigo.tempoAnim -= delta

    def CriaInimigo(self, pos, vida, dano, fase):

        chance = random.randint(1, 100)
        tipo_ = 0
        inimigo = Animation("assets/monstro verde.png", 5)
        if(fase == 1):
            inimigo = Animation("assets/monstro roxo.png", 5)
            if(chance > 80):
                tipo_ = 1
        elif(fase == 2):
            inimigo = Animation("assets/monstro azul.png", 5)
            if(chance > 70):
                tipo_ = 2
        elif(fase == 3):
            inimigo = Animation("assets/monstro amarelo.png", 5)
            if(chance > 50):
                tipo_ = 3
                pos = 6
        elif(fase == 4):
            inimigo = Animation("assets/monstro verde.png", 5)
            if(chance > 80):
                inimigo = Animation("assets/monstro roxo.png", 5)
                tipo_ = 1
            elif(chance > 60):
                inimigo = Animation("assets/monstro azul.png", 5)
                tipo_ = 2
            elif(chance > 40):
                inimigo = Animation("assets/monstro amarelo.png", 5)
                tipo_ = 3
                pos = 6
        posicao = self.PosInimigo(pos, inimigo)
        inimigo.set_position(posicao[0], posicao[1])
        if(pos == 6):
            play = Player()
            play.CriaAreia(posicao)
        inimigos_.append(inim(inimigo, vida, dano, tipo_, esperatiro, random.randint(0, 100), 0))
        


    def PosInimigo(self, pos, inimigo):
        posicao = []
        match pos:
            case 1:
                posicao = [random.uniform(-250, -50), random.uniform(0, 720)-inimigo.height]
            case 2:
                rand = random.randint(1, 2)
                match rand:
                    case 1:
                        posicao = [random.uniform(0, 880) - inimigo.width, random.uniform(-250, -50)]
                    case 2:
                        posicao = [random.uniform(0, 880), random.uniform(770, 1020)]
            case 3:
                rand = random.randint(1, 3)
                match rand:
                    case 1:
                        posicao = [random.uniform(0, 880), random.uniform(-250, -50)-inimigo.height]
                    case 2:
                        posicao = [random.uniform(0, 880) - inimigo.width, random.uniform(720, 920)]
                    case 3:
                        posicao = [random.uniform(880, 1080), random.uniform(0, 670)]
            case 4:
                rand = random.randint(1, 4)
                match rand:
                    case 1:
                        posicao = [random.uniform(-100, 1180), random.uniform(-100, 0)-inimigo.height]
                    case 2:
                        posicao = [random.uniform(-100, 0) - inimigo.width, random.uniform(-100, 820)]
                    case 3:
                        posicao = [random.uniform(1080, 1180), random.uniform(-100, 820)]
                    case 4:
                        posicao = [random.uniform(-100, 1180), random.uniform(720, 820)]
            case 5:
                rand = random.randint(1, 4)
                match rand:
                    case 1:
                        posicao = [random.uniform(-100, 1180), random.uniform(-100, 0)-inimigo.height]
                    case 2:
                        posicao = [random.uniform(-100, 0) - inimigo.width, random.uniform(-100, 820)]
                    case 3:
                        posicao = [random.uniform(1080, 1180), random.uniform(-100, 820)]
                    case 4:
                        posicao = [random.uniform(-100, 1180), random.uniform(720, 820)]
            case 6:
                posicao = [random.uniform(0, 880 - inimigo.width), random.uniform(0, 720 - inimigo.height)]
        return posicao


    def CriaInimigosPartida(self, qtd_inim, pos, tempo_espera, delta_time, fase):
        global inimigos_, contador_inimigos, contador, rodou, qualTemUpPermanente, pause, quantosPrecisaCriar
        quantosPrecisaCriar = qtd_inim
        if(pause == False):
            mor = Morto()
            if(rodou == False and contador_inimigos < qtd_inim):
                if(fase != 4):
                    qualTemUpPermanente = random.randint(2, qtd_inim-1)
                rodou = True
            if(mor.PassaEstado() == False):
                if(contador_inimigos < qtd_inim and contador <= 0):
                    self.CriaInimigo(pos, 7, 1, pos-1)
                    contador_inimigos+=1
                    contador = tempo_espera
                contador -= delta_time
        return inimigos_
    
    def AtiraInimigo(self, inimigos, player, janela, fase):
        global pause
        if(pause == False):
            mor = Morto()
            if(mor.PassaEstado() == False):
                global velBala, tirosInimigos
                for inimigo in inimigos:
                    if(inimigo.tipo == 0 or inimigo.tipo == 2 or inimigo.tipo == 3):
                        self.TiroNormal(inimigo, player, janela, inimigo.dano, fase)
                    elif(inimigo.tipo == 1):
                        self.TiroTriplo(inimigo, player, janela, inimigo.dano, 0.2, fase)
                    elif(inimigo.tipo == 10):
                        self.TiroQuintuplo(inimigo, player, janela, inimigo.dano, 0.23, fase)
                    elif(inimigo.tipo == 20):
                        self.TiroBossGelo(inimigo, player, janela, inimigo.dano)
                    elif(inimigo.tipo == 30):
                        self.BossAreia(janela.delta_time(), player)
                    elif(inimigo.tipo == 40):
                        self.TiroQuintuplo(inimigo, player, janela, inimigo.dano, 0.3, fase)
                        self.TiroBossGelo(inimigo, player, janela, inimigo.dano)
                        self.BossAreia(janela.delta_time(), player)

    def BossAreia(self, delta, player):
        global contadorBossAreia, zonaAntesAtaque, contadorZonaAntesAtaque, zonaAtaqueAreia, tempoDesaparecerAreia
        contadorBossAreia -= delta
        if(contadorBossAreia <= 0):
            zonaAntesAtaque.append(Sprite("assets/ZonaAntesAtaque.png", 1))
            zonaAntesAtaque[0].set_position(player.x + player.width/2 - zonaAntesAtaque[0].width/2, player.y + player.height/2 - zonaAntesAtaque[0].height/2)
            contadorBossAreia = 10
        if(zonaAntesAtaque != []):
            contadorZonaAntesAtaque -= delta
            if(contadorZonaAntesAtaque <= 0):
                contadorZonaAntesAtaque = 1.5
                zonaAtaqueAreia.append(Sprite("assets/AtaqueBossAreia.png", 1))
                zonaAtaqueAreia[0].set_position(zonaAntesAtaque[0].x, zonaAntesAtaque[0].y)
                zonaAntesAtaque = []
        if(zonaAtaqueAreia != []):
            tempoDesaparecerAreia -= delta
            if(tempoDesaparecerAreia <= 0):
                tempoDesaparecerAreia = 1.5
                zonaAtaqueAreia = []



    def TiroNormal(self, inimigo, player, janela, dano, fase):
        distancia = self.Distancia(player.x, player.y, inimigo.inim.x, inimigo.inim.y)
        inimigo.esprTiro -= janela.delta_time()
        if distancia <= janela.width/2 and inimigo.esprTiro <= 0:
            tipo = 0
            movX = (player.x - inimigo.inim.x)/distancia*velBala
            movY = (player.y - inimigo.inim.y)/distancia*velBala
            if fase == 0:
                bala_ = Sprite("assets/ácido .png", 1)
            elif fase == 1:
                bala_ = Sprite("assets/pedras.png", 1)
            elif fase == 2:
                bala_ = Sprite("assets/pedras.png", 1)
            elif fase == 3:
                bala_ = Sprite("assets/areia.png", 1)
            elif fase == 4:
                ram = int(inimigo.random)%3
                if ram == 0:
                    bala_ = Sprite("assets/ácido .png", 1)
                elif ram == 1:
                    bala_ = Sprite("assets/pedras.png", 1)
                elif ram == 2:
                    bala_ = Sprite("assets/areia.png", 1)
            if(inimigo.tipo == 2):
                tipo = 1
                bala_ = Sprite("assets/gelo.png", 1)
            bala_.set_position(inimigo.inim.x + inimigo.inim.width/2 - bala_.width/2, inimigo.inim.y + inimigo.inim.height/2 - bala_.height/2)
            tirosInimigos.append(Bala(bala_, movX, movY, dano, tipo, []))
            inimigo.esprTiro = 1

    def TiroTriplo(self, inimigo, player, janela, dano, angulo, fase):
        distancia = self.Distancia(player.x, player.y, inimigo.inim.x, inimigo.inim.y)
        inimigo.esprTiro -= janela.delta_time()
        if distancia <= janela.width/2 and inimigo.esprTiro <= 0:
            movX = [0, 0, 0]
            movY = [0, 0, 0]
            movX[0] = (player.x - inimigo.inim.x)/distancia*velBala
            movY[0] = (player.y - inimigo.inim.y)/distancia*velBala
            ang = angulo
            movX[1] = movX[0] + movY[0]*ang
            movY[1] = movY[0] - movX[0]*ang
            movX[2] = movX[0] - movY[0]*ang
            movY[2] = movY[0] + movX[0]*ang
            balas = []
            for i in range(3):
                if fase == 0:
                    bala_ = Sprite("assets/ácido .png", 1)
                elif fase == 1:
                    bala_ = Sprite("assets/pedras.png", 1)
                elif fase == 2:
                    bala_ = Sprite("assets/pedras.png", 1)
                elif fase == 3:
                    bala_ = Sprite("assets/areia.png", 1)
                elif fase == 4:
                    ram = int(inimigo.random)%3
                    if ram == 0:
                        bala_ = Sprite("assets/ácido .png", 1)
                    elif ram == 1:
                        bala_ = Sprite("assets/pedras.png", 1)
                    elif ram == 2:
                        bala_ = Sprite("assets/areia.png", 1)
                balas.append(bala_)
                balas[i].set_position(inimigo.inim.x + inimigo.inim.width/2 - balas[i].width/2, inimigo.inim.y + inimigo.inim.height/2 - balas[i].height/2)
            for i in range(3):
                dist = sqrt(movX[i]**2 + movY[i]**2)
                movX[i] /= dist
                movY[i] /= dist
                movX[i] *= velBala
                movY[i] *= velBala
            tirosInimigos.append(Bala(balas[0], movX[0], movY[0], dano, 0, []))
            tirosInimigos.append(Bala(balas[1], movX[1], movY[1], dano, 0, []))
            tirosInimigos.append(Bala(balas[2], movX[2], movY[2], dano, 0, []))
            inimigo.esprTiro = 1

    def TiroQuintuplo(self, inimigo, player, janela, dano, angulo, fase):
        distancia = self.Distancia(player.x, player.y, inimigo.inim.x, inimigo.inim.y)
        inimigo.esprTiro -= janela.delta_time()
        if distancia <= janela.width/2 and inimigo.esprTiro <= 0:
            movX = [0, 0, 0, 0, 0]
            movY = [0, 0, 0, 0, 0]
            movX[0] = (player.x - inimigo.inim.x)/distancia*velBala
            movY[0] = (player.y - inimigo.inim.y)/distancia*velBala
            ang = angulo
            movX[1] = movX[0] + movY[0]*ang
            movY[1] = movY[0] - movX[0]*ang
            movX[2] = movX[0] - movY[0]*ang
            movY[2] = movY[0] + movX[0]*ang
            movX[3] = movX[1] + movY[1]*ang
            movY[3] = movY[1] - movX[1]*ang
            movX[4] = movX[2] - movY[2]*ang
            movY[4] = movY[2] + movX[2]*ang
            balas = []
            for i in range(5):
                if fase == 0:
                    bala_ = Sprite("assets/ácido .png", 1)
                elif fase == 1:
                    bala_ = Sprite("assets/pedras.png", 1)
                elif fase == 2:
                    bala_ = Sprite("assets/pedras.png", 1)
                elif fase == 3:
                    bala_ = Sprite("assets/areia.png", 1)
                elif fase == 4:
                    ram = int(inimigo.random)%3
                    if ram == 0:
                        bala_ = Sprite("assets/ácido .png", 1)
                    elif ram == 1:
                        bala_ = Sprite("assets/pedras.png", 1)
                    elif ram == 2:
                        bala_ = Sprite("assets/areia.png", 1)
                balas.append(bala_)
                balas[i].set_position(inimigo.inim.x + inimigo.inim.width/2 - balas[i].width/2, inimigo.inim.y + inimigo.inim.height/2 - balas[i].height/2)
            for i in range(5):
                dist = sqrt(movX[i]**2 + movY[i]**2)
                movX[i] /= dist
                movY[i] /= dist
                movX[i] *= velBala
                movY[i] *= velBala
            tirosInimigos.append(Bala(balas[0], movX[0], movY[0], dano, 0, []))
            tirosInimigos.append(Bala(balas[1], movX[1], movY[1], dano, 0, []))
            tirosInimigos.append(Bala(balas[2], movX[2], movY[2], dano, 0, []))
            tirosInimigos.append(Bala(balas[3], movX[3], movY[3], dano, 0, []))
            tirosInimigos.append(Bala(balas[4], movX[4], movY[4], dano, 0, []))
            if inimigo.tipo != 40:
                inimigo.esprTiro = 0.75
            else:
                inimigo.esprTiro = 2

    def TiroBossGelo(self, inimigo, player, janela, dano):
        global tirosInimigos, esperatiroBoss, esperatiroBossFinalGelo
        distancia = self.Distancia(player.x, player.y, inimigo.inim.x, inimigo.inim.y)
        if inimigo.tipo != 40:
            inimigo.esprTiro -= janela.delta_time()
            if distancia <= janela.width/2 and inimigo.esprTiro <= 0:
                movX = (player.x - inimigo.inim.x)/distancia*velBala
                movY = (player.y - inimigo.inim.y)/distancia*velBala
                bala = Sprite("assets/BombaGelo.png", 1)
                bala.set_position(inimigo.inim.x + inimigo.inim.width/2 - bala.width/2, inimigo.inim.y + inimigo.inim.height/2 - bala.height/2)
                tirosInimigos.append(Bala(bala, movX, movY, dano, 2, [player.x + player.width/2, player.y + player.height/2]))
                inimigo.esprTiro = esperatiroBoss*6
        else:
            esperatiroBossFinalGelo -= janela.delta_time()
            if distancia <= janela.width/2 and esperatiroBossFinalGelo <= 0:
                movX = (player.x - inimigo.inim.x)/distancia*velBala
                movY = (player.y - inimigo.inim.y)/distancia*velBala
                bala = Sprite("assets/BombaGelo.png", 1)
                bala.set_position(inimigo.inim.x + inimigo.inim.width/2 - bala.width/2, inimigo.inim.y + inimigo.inim.height/2 - bala.height/2)
                tirosInimigos.append(Bala(bala, movX, movY, dano, 2, [player.x + player.width/2, player.y + player.height/2]))
                esperatiroBossFinalGelo = esperatiroBoss*8


    def MovimentaBalas(self, delta, janela):
        global tirosInimigos, velBala, zonaAntesAtaque, zonaAtaqueAreia, pause
        if(pause == False):
            mor = Morto()
            if(mor.PassaEstado() == False):
                for bala in tirosInimigos:
                    if(bala.tipo != 2):
                        bala.bala.x += bala.objx*delta
                        bala.bala.y += bala.objy*delta
                        if((bala.bala.x > janela.width + 30 or bala.bala.x < -30 - bala.bala.width) or (bala.bala.y < -30 - bala.bala.height or bala.bala.y > janela.height + 30)):
                            tirosInimigos.remove(bala)
                    else:
                        dist = self.Distancia(bala.playerPos[0], bala.playerPos[1], bala.bala.x, bala.bala.y)
                        if(dist > 60):
                            bala.bala.x += bala.objx*delta
                            bala.bala.y += bala.objy*delta
                        else:
                            play = Player()
                            play.CriaZonaGelo([bala.bala.x + bala.bala.width/2, bala.bala.y + bala.bala.height/2])
                            tirosInimigos.remove(bala)
        return tirosInimigos, zonaAntesAtaque, zonaAtaqueAreia

    def ColBalasComPlayer(self, player, ricochete):
        play = Player()
        if(play.PassaIntangivel() == False):
            global tirosInimigos
            for bala in tirosInimigos:
                dist = self.Distancia(player.x + player.width/2, player.y + player.height/2, bala.bala.x + bala.bala.width/2, bala.bala.y + bala.bala.height/2)
                if(dist <= 30):
                    play = Player()
                    if(ricochete):
                        num = random.randint(1, 100)
                        if(num > 70):
                            play.PerdeVidaPlayer(bala.dano/2)
                            play.CriaNovaBala(bala.objx, bala.objy, bala.tipo, bala.dano)
                            if(bala.tipo == 1):
                                play.ReduzVelGelo()
                            tirosInimigos.remove(bala)
                        else:
                            play.PerdeVidaPlayer(bala.dano)
                            if(bala.tipo == 1):
                                play.ReduzVelGelo()
                            tirosInimigos.remove(bala)
                    else:
                        play.PerdeVidaPlayer(bala.dano)
                        if(bala.tipo == 1):
                            play.ReduzVelGelo()
                        tirosInimigos.remove(bala)



    def MoveInimigos(self, inimigos, player, maxDist, velInimigo, delta_time):
        global pause
        if(pause == False):
            mor = Morto()
            if(mor.PassaEstado() == False):
                for inimigo in inimigos:
                    if(inimigo.tipo != 30):
                        distancia = self.Distancia(player.x, player.y, inimigo.inim.x, inimigo.inim.y)
                        if(inimigo.tipo != 40):
                            if distancia > maxDist:
                                movx = (player.x - inimigo.inim.x)/distancia*velInimigo
                                movy = (player.y - inimigo.inim.y)/distancia*velInimigo
                                inimigo.inim.x += movx*delta_time
                                inimigo.inim.y += movy*delta_time
                        else:
                            if distancia > maxDist*3:
                                movx = (player.x - inimigo.inim.x)/distancia*velInimigo
                                movy = (player.y - inimigo.inim.y)/distancia*velInimigo
                                inimigo.inim.x += movx*delta_time
                                inimigo.inim.y += movy*delta_time


    def CriaBoss(self, fase):
        global inimigos_, esperatiroBoss
        if(fase == 1):
            inimigo = Animation("assets/BossCidade.png", 5)
            inimigo.set_position(540-inimigo.width/2, -100)
            inimigos_.append(inim(inimigo, 30, 2, 10, esperatiroBoss, random.randint(0, 100), 0))
        elif(fase == 2):
            inimigo = Animation("assets/BossGelo.png", 5)
            inimigo.set_position(540-inimigo.width/2, -100)
            inimigos_.append(inim(inimigo, 40, 5, 20, esperatiroBoss*6, random.randint(0, 100), 0))
        elif(fase == 3):
            inimigo = Animation("assets/bola2.png", 1)
            inimigo.set_position(540-inimigo.width/2, -100)
            inimigos_.append(inim(inimigo, 25, 5, 30, esperatiroBoss*5, random.randint(0, 100), 0))
        elif(fase == 4):
            inimigo = Animation("assets/BossFinal.png", 5)
            inimigo.set_position(540-inimigo.width/2, -100)
            inimigos_.append(inim(inimigo, 60, 8, 40, esperatiroBoss*2, random.randint(0, 100), 0))

    
    
    def CriaUpPermanente(self, x, y):
        pe = perma()
        pe.CriaUpPerma([x, y])


    def VerificaMorteInimigos(self, inimigos, fase):
        global contador,zonaAtaqueAreia, rodou, contMorte, qualTemUpPermanente, pause, contador_inimigos, quantosPrecisaCriar
        paus = Pause()
        pause = paus.PassaPause()
        for inimigo in inimigos:
            if inimigo.vida <= 0:
                contMorte += 1
                if(contMorte == qualTemUpPermanente):
                    self.CriaUpPermanente(inimigo.inim.x + inimigo.inim.width/2, inimigo.inim.y + inimigo.inim.height/2)
                if(len(inimigos) == 1 and quantosPrecisaCriar == contador_inimigos):
                    play = Player()
                    if(inimigo.tipo < 10):    
                        if(fase == 0):
                            play.CriaItem(inimigo.inim.x + inimigo.inim.width/2, inimigo.inim.y + inimigo.inim.height/2, fase)
                            contador = 3
                        elif(fase == 1):
                            self.CriaBoss(fase)
                        elif(fase == 2):
                            self.CriaBoss(fase)
                        elif(fase == 3):
                            self.CriaBoss(fase)
                        elif(fase == 4):
                            self.CriaBoss(fase)
                        contador = 3
                    else:
                        if(inimigo.tipo != 30):
                            play.CriaItem(inimigo.inim.x + inimigo.inim.width/2, inimigo.inim.y + inimigo.inim.height/2, fase)
                        else:
                            play.CriaItem(zonaAtaqueAreia[0].x + zonaAtaqueAreia[0].width/2, zonaAtaqueAreia[0].y + zonaAtaqueAreia[0].height/2, fase)
                            zonaAtaqueAreia = []
                        contador = 3
                    rodou = False
                    contMorte = 0
                else:
                    ran = random.randint(1, 100)
                    if(ran > 90):
                        play = Player()
                        play.CriaUpTemporario([inimigo.inim.x + inimigo.inim.width/2, inimigo.inim.y + inimigo.inim.height/2])
                        
                inimigos.remove(inimigo)

    
    def ColisorInimigo(self, inimigos, player):
        upsPerma = perma().PassaUpPerma()
        for inimigo in inimigos:
            for up in upsPerma:
                dist = self.Distancia(inimigo.inim.x + inimigo.inim.width/2, inimigo.inim.y + inimigo.inim.height/2, up.x + up.width/2, up.y + up.height/2)
                if(dist <= 60):
                    perma().DeletaUpPerma()
            soma_raios = inimigo.inim.width/2 + player.width/2
            distacia = self.Distancia(player.x, player.y, inimigo.inim.x, inimigo.inim.y)
            if distacia < soma_raios:
                sobreposicao = soma_raios - distacia
                distx = (inimigo.inim.x - player.x)/distacia
                disty = (inimigo.inim.y - player.y)/distacia
                player.x -= distx*sobreposicao*8/10
                player.y -= disty*sobreposicao*8/10
                inimigo.inim.x += distx*sobreposicao*2/10
                inimigo.inim.y += disty*sobreposicao*2/10

    def ZeraInimigos(self):
        global inimigos_, tirosInimigos, contador_inimigos, contador
        contador_inimigos = 0
        contador = 0
        inimigos_ = []
        tirosInimigos = []