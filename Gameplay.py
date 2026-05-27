from PPlay.window import*
from PPlay.sprite import*
from PPlay.mouse import*
from PPlay.collision import*
from PPlay.animation import*
from PodeClicar import PodeClick
from Pause import Pause
from DesenhoVida import vida
from Morto import Morto
from Bala import Bala
from math import sqrt
from upPerma import perma
import copy
import random


dano = 1
vel_player = [0, 0]
velMaxPlayer = 130
velPlayer = 130
vidaPlayer = 15
maxVidaPlayer = 15

upsPerma = [[] for _ in range(5)]
textoUpsPerma = [[] for _ in range(5)]
upsAparentes = [[] for _ in range(3)]

upsColetados = []
japegouUpFase = [False, False, False, False, True]


qualAnimPlayer = 0
contadorVel = 0
contadorDelay = 0
contadorIntang = 0
tempoDano = 0

voltaTelaInicial = False
passaFase = False
ganhou = False
intangivel = False
entrouAgoraZonaGelo = False
entrouAgoraZonaMonstro = False
ricochete = False
player_mexendo = False

velBala = 300
balas = []
delayMoreTiro = 0.3
delayMaxTiro = 0.3
delayTiro = 0

pause = False

player = []
vida_playerIMG = []
player_image = []
barra_lateral = []
fundo_morte = []
botao_reiniciar = []
botao_sair = []
botao_proxima = []
botao_Fim = []
itens = []
areias = []
zonasGelo =[]
upsTemp = []

back = []

contadorTempoAnim = 0

class ZonaGelo:
    def __init__(self, zona, tempo):
        self.zona = zona
        self.tempo = tempo

class Areia:
    def __init__(self, areia, tempo):
        self.areia = areia
        self.tempo = tempo
    
class Up:
    def __init__(self, up, tipo, tempo):
        self.up = up
        self.tipo = tipo
        self.tempo = tempo

class Player:

    def Pausa(self):
        global pause
        pause = True

    def AnimandoPlayer(self, delta):
        global qualAnimPlayer, player_mexendo, contadorTempoAnim
        mor = Morto()
        pa = Pause()
        if(not mor.PassaEstado() and not pa.PassaPause()):
            if qualAnimPlayer == 0:
                if not player_mexendo:
                    player.set_curr_frame(0)
                else:
                    if(contadorTempoAnim <= 0):
                        contadorTempoAnim = 0.2
                        if(player.get_curr_frame() >= 3):
                            player.set_curr_frame(0)
                        else:
                            player.set_curr_frame(player.get_curr_frame()+1)
            elif qualAnimPlayer == 1:
                if not player_mexendo:
                    player.set_curr_frame(4)
                else:
                    if(contadorTempoAnim <= 0):
                        contadorTempoAnim = 0.2
                        if(player.get_curr_frame() >= 7 or player.get_curr_frame() <= 3):
                            player.set_curr_frame(4)
                        else:
                            player.set_curr_frame(player.get_curr_frame()+1)
            elif qualAnimPlayer == 2:
                if not player_mexendo:
                    player.set_curr_frame(8)
                else:
                    if(contadorTempoAnim <= 0):
                        contadorTempoAnim = 0.2
                        if(player.get_curr_frame() >= 11 or player.get_curr_frame() <= 7):
                            player.set_curr_frame(8)
                        else:
                            player.set_curr_frame(player.get_curr_frame()+1)
            elif qualAnimPlayer == 3:
                if not player_mexendo:
                    player.set_curr_frame(12)
                else:
                    if(contadorTempoAnim <= 0):
                        contadorTempoAnim = 0.2
                        if(player.get_curr_frame() >= 15 or player.get_curr_frame() <= 11):
                            player.set_curr_frame(12)
                        else:
                            player.set_curr_frame(player.get_curr_frame()+1)
            contadorTempoAnim -= delta

    def IninGameplay(self, janela):
        global barra_lateral, player_image, vida_playerIMG, player, fundo_morte, botao_sair, botao_reiniciar, voltaTelaInicial, botao_proxima, upsPerma, textoUpsPerma
        global back
        
        player = Animation("assets/nora.png", 16, True)
        barra_lateral = Sprite("assets/lateral.png", 1)
        player_image = Sprite("assets/rostinho - vida.png", 1)
        vida_playerIMG = Sprite("assets/vida_player.png", 1)
        fundo_morte = Sprite("assets/fundo_morte.png", 1)
        botao_reiniciar = Sprite("assets/botão_reiniciar.png", 1)
        botao_sair = Sprite("assets/botão_sair.png", 1)
        botao_proxima = Sprite("assets/botão_proxima.png", 1)

        upsPerma[0] = Sprite("assets/UpsPerma/UpPermanenteVelTiro.png", 1)
        upsPerma[1] = Sprite("assets/UpsPerma/UpPermanenteMaisVida.png", 1)
        upsPerma[2] = Sprite("assets/UpsPerma/UpPermanenteMaisDano.png", 1)
        upsPerma[3] = Sprite("assets/UpsPerma/UpPermanenteVelMovimento.png", 1)
        upsPerma[4] = Sprite("assets/UpsPerma/UpPermanenteRicochete.png", 1)
        textoUpsPerma[0] = Sprite("assets/UpsPerma/TextoUpPermaVelTiro.png", 1)
        textoUpsPerma[1] = Sprite("assets/UpsPerma/TextoUpPermaMaisVida.png", 1)
        textoUpsPerma[2] = Sprite("assets/UpsPerma/TextoUpPermaMaisDano.png", 1)
        textoUpsPerma[3] = Sprite("assets/UpsPerma/TextoUpPermaVelMovimento.png", 1)
        textoUpsPerma[4] = Sprite("assets/UpsPerma/TextoUpPermaRicochete.png", 1)

        back = []
        back.append(Sprite("assets/praia.png", 1))
        back.append(Sprite("assets/cidade.png", 1))
        back.append(Sprite("assets/montanha_de_gelo.png", 1))
        back.append(Sprite("assets/deserto.png", 1))
        back.append(Sprite("assets/fase final.png", 1))

        botao_reiniciar.set_position(janela.width/2 - botao_reiniciar.width/2, 220)
        botao_sair.set_position(janela.width/2 - botao_sair.width/2, 400)
        player.set_position(janela.width/2 - player.width/2,janela.height/2 - player.height/2)
        botao_proxima.set_position(janela.width/2 - botao_proxima.width/2, janela.height/2 - botao_proxima.height/2)
        barra_lateral.set_position(janela.width - barra_lateral.width, 0)
        player_image.set_position(905, 27)
        vida_playerIMG.set_position(19, 19)
        voltaTelaInicial = False
        mor = Morto()
        mor.FicaVivo()

        

    def MovimentoPlayer(self, teclado, janela, delta):
        global pause, ricochete
        mor = Morto()
        paus = Pause()
        pause = paus.PassaPause()
        if(mor.PassaEstado() == False):
            global vel_player, velPlayer, barra_lateral, player, itens, areias, contadorVel, upsTemp, contadorDelay, tempoDano, player_mexendo
            global delayMoreTiro, delayMaxTiro, vidaPlayer, intangivel, contadorIntang, zonasGelo, entrouAgoraZonaGelo, qualAnimPlayer
            if(pause == False):
                vel_player[0] = 0
                vel_player[1] = 0
                if(((teclado.key_pressed("w") or teclado.key_pressed("up"))and player.y > 0) and player.y > 0):
                    vel_player[1] -= velPlayer
                    qualAnimPlayer = 1
                if(((teclado.key_pressed("s") or teclado.key_pressed("down")) and player.y < janela.height - player.height) and player.y < janela.height):
                    vel_player[1] += velPlayer
                    qualAnimPlayer = 0
                if(((teclado.key_pressed("d") or teclado.key_pressed("right")) and player.x < janela.width - player.width) and player.x <  janela.width - barra_lateral.width - player.width):
                    vel_player[0] += velPlayer
                    qualAnimPlayer = 2
                if(((teclado.key_pressed("a") or teclado.key_pressed("left")) and player.x > 0) and player.x > 0):
                    vel_player[0] -= velPlayer
                    qualAnimPlayer = 3

                if((teclado.key_pressed("w") or teclado.key_pressed("up"))):
                    player_mexendo = True
                elif((teclado.key_pressed("a") or teclado.key_pressed("left"))):
                    player_mexendo = True
                elif((teclado.key_pressed("s") or teclado.key_pressed("down"))):
                    player_mexendo = True
                elif((teclado.key_pressed("d") or teclado.key_pressed("right"))):
                    player_mexendo = True
                else:
                    player_mexendo = False

                player.x += vel_player[0]*delta
                player.y += vel_player[1]*delta

                if(contadorVel > 0):
                    contadorVel -= delta
                elif(velPlayer != velMaxPlayer):
                    velPlayer = velMaxPlayer

                if(contadorDelay > 0):
                    contadorDelay -= delta
                elif(delayMaxTiro != delayMoreTiro):
                    delayMaxTiro = delayMoreTiro

                if(contadorIntang > 0):
                    contadorIntang -= delta
                elif(intangivel != False):
                    intangivel = False
                
                if(areias != []):
                    from Inimigos import Inimigos_
                    for areia in areias:
                        dist = Inimigos_.Distancia(self, areia.areia.x + areia.areia.width/2, areia.areia.y + areia.areia.height/2, player.x + player.width/2, player.y + player.height/2)
                        if(dist <= 50):
                            self.ReduzVelAreia()
                            areias.remove(areia)

                        if(areia.tempo > 0):
                            areia.tempo -= delta
                        else:
                            areias.remove(areia)

                if(zonasGelo != []):
                    for zona in zonasGelo:
                        dist = sqrt((player.x + player.width/2 - zona.zona.x - zona.zona.width/2)**2 + (player.y + player.width/2 - zona.zona.y - zona.zona.width/2)**2)
                        if(dist <= player.width/2 + zona.zona.width/2):
                            self.ReduzVelZonaGelo()
                            if(entrouAgoraZonaGelo == False):
                                self.PerdeVidaPlayer(2)
                                entrouAgoraZonaGelo = True
                        else:
                            entrouAgoraZonaGelo = False
                        if(zona.tempo > 0):
                            zona.tempo -= delta
                        else:
                            zonasGelo.remove(zona)

                if(itens != []):
                    from Inimigos import Inimigos_
                    dist = Inimigos_.Distancia(self, player.x + player.width/2, player.y + player.height/2, itens[0].x + itens[0].width/2, itens[0].y + itens[0].height/2)
                    if(dist <= 40):
                        itens.remove(itens[0])
                        self.Ganhou()

                if(upsTemp != []):
                    for up in upsTemp:
                        if up.tempo > 0:
                            up.tempo -= delta
                        else: upsTemp.remove(up)
                        from Inimigos import Inimigos_
                        dist = Inimigos_.Distancia(self, up.up.x + up.up.width/2, up.up.y + up.up.height/2, player.x + player.width/2, player.y + player.height/2)
                        if(dist <= 35):
                            if(up.tipo == 0):
                                velPlayer *= 1.4
                                contadorVel = 10
                            elif(up.tipo == 1):
                                delayMaxTiro *= 0.5
                                contadorDelay = 10
                            elif(up.tipo == 2):
                                vidaPlayer += int(maxVidaPlayer*0.3)
                                if(vidaPlayer > maxVidaPlayer): vidaPlayer = maxVidaPlayer
                            elif(up.tipo == 3):
                                intangivel = True
                                contadorIntang = 8

                            upsTemp.remove(up)

                tempoDano -= delta



        return player, ricochete
    
    def CriaNovaBala(self, dirx, diry, tipo, dano):
        global balas
        if(tipo == 0):
            tiro = Sprite("assets/bala.png", 1)
        else:
            tiro = Sprite("assets/bala_gelo.png", 1)
        tiro.set_position(player.x + player.width/2 - tiro.width/2, player.y + player.height/2 - tiro.height/2)
        balas.append(Bala(tiro, -dirx, -diry, dano, tipo, [0 ,0]))

    
    def PerdeVidaPlayer(self, dano):
        global vidaPlayer, tempoDano
        if(tempoDano <= 0):
            vidaPlayer -= dano
            tempoDano = 0.1
        if(vidaPlayer < 0): vidaPlayer = 0
        if(vidaPlayer == 0):
            mor = Morto()
            mor.FicaMorto()


    def Derrota(self, mouse, janela):
        global botao_reiniciar, botao_sair, voltaTelaInicial, vidaPlayer, balas, maxVidaPlayer, areias, itens, pause
        clic = PodeClick()
        mor = Morto()
        if(ganhou == False and pause == False):
            if(mouse.is_button_pressed(1) and clic.PdClicar()):
                from Inimigos import Inimigos_
                inim = Inimigos_()
                if(mouse.is_over_object(botao_reiniciar)):
                    mor.FicaVivo()
                    inim.ZeraInimigos()
                    self.ZeraTudo()
                    vidaPlayer = maxVidaPlayer
                    player.set_position(janela.width/2 - player.width/2,janela.height/2 - player.height/2)
                if(mouse.is_over_object(botao_sair)):
                    mor.FicaVivo()
                    inim.ZeraInimigos()
                    self.ZeraTudo()
                    vidaPlayer = maxVidaPlayer
                    voltaTelaInicial = True

    def Ganhou(self):
        global ganhou
        mor = Morto()
        mor.FicaMorto()
        ganhou = True

    def Vitoria(self, mouse, janela, fase):
        global vidaPlayer, balas, maxVidaPlayer, botao_proxima, ganhou, passaFase, areias, itens, pause, botao_sair
        if(ganhou and pause == False):
            clic = PodeClick()
            mor = Morto()
            if(fase != 4):
                if(mouse.is_button_pressed(1) and clic.PdClicar()):
                    if(mouse.is_over_object(botao_proxima)):
                        from Inimigos import Inimigos_
                        inim = Inimigos_()
                        inim.ZeraInimigos()
                        self.ZeraTudo()
                        vidaPlayer = maxVidaPlayer
                        player.set_position(janela.width/2 - player.width/2,janela.height/2 - player.height/2)
                        mor.FicaVivo()
                        ganhou = False
                        passaFase = True
            else:
                if(mouse.is_button_pressed(1) and clic.PdClicar()):
                    if(mouse.is_over_object(botao_sair)):
                        janela.close()
 
                

    def VoltaTelaInicial(self):
        return voltaTelaInicial
    
    def PassaFase(self):
        return passaFase
    def PassaIntangivel(self):
        return intangivel
    def ReiniciaParametroPassaFase(self):
        global passaFase
        passaFase = False
    
    
    def DesenhaBalas(self):
        global balas
        for bala in balas:
            bala.bala.draw()

    def EscolheUpAleatorio(self, num1, num2):
        global upsPerma
        n = num1
        while n == num1 or n == num2:
            n = random.randint(0, len(upsPerma)-1)
        return n

    def PegaUpPermanete(self):
        paus = Pause()
        paus.Pausa()
        upsAparentes[0] = self.EscolheUpAleatorio(-1, -1)
        upsAparentes[1] = self.EscolheUpAleatorio(upsAparentes[0], -1)
        upsAparentes[2] = self.EscolheUpAleatorio(upsAparentes[0], upsAparentes[1])

    def AplicaUpPego(self, numeroUp):
        global delayMoreTiro, vidaPlayer, maxVidaPlayer, dano, velMaxPlayer, velPlayer, ricochete
        if(numeroUp == 0):
            delayMoreTiro -= 0.06
        elif(numeroUp == 1):
            vidaPlayer += 10
            maxVidaPlayer += 10
        elif(numeroUp == 2):
            dano += 1
        elif(numeroUp == 3):
            velMaxPlayer *= 1.3
            velPlayer *= 1.3
        elif(numeroUp == 3):
            ricochete = True


    def escolheUp(self, janela):
        global fundo_morte, upsPerma, textoUpsPerma, upsAparentes, upsColetados
        if(pause):
            fundo_morte.draw()
            upsPerma[upsAparentes[0]].set_position(280, 300)
            upsPerma[upsAparentes[1]].set_position(480, 300)
            upsPerma[upsAparentes[2]].set_position(680, 300)
            upsPerma[upsAparentes[0]].draw()
            upsPerma[upsAparentes[1]].draw()
            upsPerma[upsAparentes[2]].draw()
            textoUpsPerma[upsAparentes[0]].set_position(250, 418)
            textoUpsPerma[upsAparentes[1]].set_position(450, 418)
            textoUpsPerma[upsAparentes[2]].set_position(650, 418)
            textoUpsPerma[upsAparentes[0]].draw()
            textoUpsPerma[upsAparentes[1]].draw()
            textoUpsPerma[upsAparentes[2]].draw()

            janela.draw_text("Escolha um Upgrade", 280, 120, 65, (255, 255, 255), "Arial", False, False)

            rato = Mouse()
            pd = PodeClick()
            paus = Pause()
            if(rato.is_button_pressed(1) and pd.PdClicar()):
                remover = []
                removerTxt = []
                if(rato.is_over_object(upsPerma[upsAparentes[0]])):
                    upsColetados.append(upsPerma[upsAparentes[0]])
                    remover = upsPerma[upsAparentes[0]]
                    removerTxt = textoUpsPerma[upsAparentes[0]]
                    self.AplicaUpPego(upsAparentes[0])
                    paus.Despausa()
                if(rato.is_over_object(upsPerma[upsAparentes[1]])):
                    upsColetados.append(upsPerma[upsAparentes[1]])
                    remover = upsPerma[upsAparentes[1]]
                    removerTxt = textoUpsPerma[upsAparentes[1]]
                    self.AplicaUpPego(upsAparentes[1])
                    paus.Despausa()
                if(rato.is_over_object(upsPerma[upsAparentes[2]])):
                    upsColetados.append(upsPerma[upsAparentes[2]])
                    remover = upsPerma[upsAparentes[2]]
                    removerTxt = textoUpsPerma[upsAparentes[2]]
                    self.AplicaUpPego(upsAparentes[2])
                    paus.Despausa()
                if(remover != []):
                    upsPerma.remove(remover)
                if(removerTxt != []):
                    textoUpsPerma.remove(removerTxt)


        
    def upPermaEDesenhoBossGelo(self, inimigos, z2, fase):
        global entrouAgoraZonaMonstro, japegouUpFase
        from Inimigos import Inimigos_
        for z in z2:
            dist = Inimigos_.Distancia(self, player.x + player.width/2, player.y + player.height/2, z.x + z.width/2, z.y + z.height/2)
            if(dist <= 130):
                if(entrouAgoraZonaMonstro == False):
                    self.PerdeVidaPlayer(6)
                    entrouAgoraZonaMonstro = True
            else:
                entrouAgoraZonaMonstro = False
                
            for bala in balas:
                dist = Inimigos_.Distancia(self, bala.bala.x + bala.bala.width/2, bala.bala.y + bala.bala.height/2, z.x + z.width/2, z.y + z.height/2)
                if(dist <= bala.bala.width/2 + z.width/2 and len(inimigos) > 0):
                    inimigos[0].vida -= 1
                    balas.remove(bala)
        if japegouUpFase[fase] == False:
            upsPerma = perma().PassaUpPerma()
            for up in upsPerma:
                dist = Inimigos_.Distancia(self, player.x + player.width/2, player.y + player.height/2, up.x + up.width/2, up.y + up.height/2)
                if(dist <= 60):
                    perma().DeletaUpPerma()
                    japegouUpFase[fase] = True
                    self.PegaUpPermanete()

    def DesenhaUpsAdquiridos(self):
        global upsColetados
        x = 930
        y = 600
        var = -30
        for item in upsColetados:
            item.set_position(x + var, y)
            item.draw()
            var *= -1
            y -= 130
    
    def DesenhaTela(self, janela, inimigos, tiroInimigos, z1, z2, fase):
        global barra_lateral, player_image, vida_playerIMG, player, vidaPlayer, maxVidaPlayer, itens, areias, upsTemp, zonasGelo, balas, japegouUpFase, botao_Fim, back
        upsPerma = perma().PassaUpPerma()
        self.upPermaEDesenhoBossGelo(inimigos, z2, fase)
        vid = vida()
        janela.set_background_color((50, 100, 255))
        back[fase].draw()
        for z in z1:
            z.draw()
        for z in z2:
            z.draw()
        for areia in areias:
            areia.areia.draw()
        for zona in zonasGelo:
            zona.zona.draw()
        for inimigo in inimigos:
            inimigo.inim.draw()
        if japegouUpFase[fase] == False:
            for up in upsPerma:
                up.draw()
        for up in upsTemp:
            up.up.draw()
        self.DesenhaBalas()
        for bala in tiroInimigos:
            bala.bala.draw()
        player.draw()
        barra_lateral.draw()
        self.DesenhaUpsAdquiridos()
        vid.PassaVida(vidaPlayer, maxVidaPlayer).draw()
        player_image.draw()
        
        mor = Morto()
        for item in itens:
            item.draw()
            item.update()
        if(mor.PassaEstado()): 
            fundo_morte.draw()
            if(ganhou == False):
                botao_reiniciar.draw()
                botao_sair.draw()
            else:
                if(fase != 4):
                    botao_proxima.draw()
                else:
                    janela.draw_text("Obrigado por jogar!", 220, 150, 90, (0, 0, 0), 'Arial', False, False)
                    botao_sair.draw()
        self.escolheUp(janela)


        
    def MovimentaBalas(self, delta, janela):
        global pause
        if(pause == False):
            mor = Morto()
            if(mor.PassaEstado() == False):
                global balas, velBala
                for bala in balas:
                    bala.bala.x += bala.objx*delta
                    bala.bala.y += bala.objy*delta
                    if((bala.bala.x > janela.width + 30 or bala.bala.x < -30 - bala.bala.width) or (bala.bala.y < -30 - bala.bala.height or bala.bala.y > janela.height + 30)):
                        balas.remove(bala)
        

    def Atirar(self, mouse, delta):
        global pause, dano
        if(pause == False):
            mor = Morto()
            if(mor.PassaEstado() == False):
                global player, balas, delayTiro
                delayTiro -= delta
                clic = PodeClick()
                if((mouse.is_button_pressed(1) and clic.PdClicar()) and delayTiro <= 0):
                    posM = mouse.get_position()
                    bala_ = Sprite("assets/bala.png", 1)
                    movX = (posM[0]- 80 - player.x + player.width/2)
                    movY = (posM[1]- 80 - player.y + player.height/2)
                    modulo = sqrt(movX**2 + movY**2)
                    bala = Bala(bala_, movX/modulo*velBala, movY/modulo*velBala, dano, 0, [])
                    bala.bala.set_position(player.x + player.width/2 - bala.bala.width/2, player.y + player.height/2 - bala.bala.height/2)
                    balas.append(bala)
                    delayTiro = delayMaxTiro

    def ColBalasInimigos(self, inimigos):
        global balas
        for bala in balas:
            remover = []
            for inimigo in inimigos:
                posBalaVdd = [bala.bala.x + bala.bala.width/2, bala.bala.y + bala.bala.height/2]
                posInimigoVdd = [inimigo.inim.x + inimigo.inim.width/2, inimigo.inim.y + inimigo.inim.height/2]
                distancia = sqrt(abs(posInimigoVdd[0] - posBalaVdd[0])**2 + abs(posInimigoVdd[1] - posBalaVdd[1])**2)
                if   distancia <= inimigo.inim.width/2 + bala.bala.width/2:
                    inimigo.vida -= bala.dano
                    remover.append(bala)
            for bala in remover:
                if bala in balas:
                    balas.remove(bala)
            remover = []

    def CriaItem(self, posx, posy, fase):
        global itens, ganhou
        if(fase == 0):
            item = Sprite("assets/Itens/coração_do_mar.png", 10)
        elif(fase == 1):
            item = Sprite("assets/Itens/safira_da_luz.png", 10)
        elif(fase == 2):
            item = Sprite("assets/Itens/cristal_de_areia.png", 10)
        elif(fase == 3):
            item = Sprite("assets/Itens/gelo_da_alma.png", 10)
        elif(fase == 4):
            ganhou = True
            mor = Morto()
            mor.FicaMorto()
        if(fase != 4):
            item.set_total_duration(1800)
            item.set_position(posx - item.width/2, posy - item.height/2)
            itens.append(item)

    def ReduzVelGelo(self):
        global velPlayer, contadorVel
        velPlayer = velMaxPlayer/2
        contadorVel = 4

    def ReduzVelAreia(self):
        global velPlayer, contadorVel
        velPlayer = 0
        contadorVel = 2

    def ReduzVelZonaGelo(self):
        global velPlayer, contadorVel
        velPlayer = velMaxPlayer/2
        contadorVel = 0.2

    def CriaAreia(self, pos):
        global areias
        areia = Sprite("assets/areia_movediça.png", 1)
        areia.set_position(pos[0], pos[1])
        areias.append(Areia(areia, 10))

    def CriaZonaGelo(self, pos):
        global zonasGelo
        gelo = Sprite("assets/AreaGelo.png", 1)
        gelo.set_position(pos[0] - gelo.width/2, pos[1]-gelo.height/2)
        zonasGelo.append(ZonaGelo(gelo, 5))

    def CriaUpTemporario(self, pos):
        global upsTemp
        ran = random.randint(0, 3)
        match ran:
            case 0:
                up = Sprite("assets/UpVel.png", 1)
            case 1:
                up = Sprite("assets/UpTiro.png", 1)
            case 2:
                up = Sprite("assets/UpVida.png", 1)
            case 3:
                up = Sprite("assets/UpIntangivel.png", 1)
        up.set_position(pos[0] - up.width/2, pos[1] - up.height/2)
        upsTemp.append(Up(up, ran, 7))

    def ZeraTudo(self):
        global balas, areias, itens, upsTemp, velPlayer, delayMaxTiro, zonasGelo
        balas = []
        areias = []
        zonasGelo = []
        itens = []
        upsTemp = []
        velPlayer = velMaxPlayer
        delayMaxTiro = delayMoreTiro

                    


            
