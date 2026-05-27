from PPlay.window import*
from PPlay.sprite import*
from PPlay.keyboard import*
from PPlay.mouse import*
from Morto import Morto
from PodeClicar import PodeClick



def main():
    from Inimigos import Inimigos_
    from Gameplay import Player

    janela = Window(1080, 720)
    teclado = Window.get_keyboard()
    janela.set_title("Operação extinção")
    back = Sprite("assets/telaEsticada.png", 1)

    inim = Inimigos_()
    play = Player()
    clic = PodeClick()

    vetQtdInim = [10, 11, 12, 13, 14]
    vetTempEspera = [2.7, 2.7, 2.7, 2.7, 3]

    modoJogo = 0
    fase = 0
    rato = Mouse()

    botaoJogar = Sprite("assets/botão_jogar.png", 1)
    botaoSair = Sprite("assets/botão_sair.png", 1)
    botaoJogar.set_position(janela.width/2 - botaoJogar.width/2, 220)
    botaoSair.set_position(janela.width/2 - botaoSair.width/2, 400)

    

    jump = Sprite("assets/jumpscare.png", 1)

    while(True):
        clic.DiminuiContador(janela.delta_time())

        if(modoJogo == 0):
            back.draw()
            botaoJogar.draw()
            botaoSair.draw()
            if(rato.is_button_pressed(1) and clic.PdClicar()):
                if(rato.is_over_object(botaoJogar)):
                    play.IninGameplay(janela)
                    modoJogo = 1
                if(rato.is_over_object(botaoSair)):
                    janela.close()

        if(modoJogo == 1):
            player, ricochete = play.MovimentoPlayer(teclado, janela, janela.delta_time())
            inimigos = inim.CriaInimigosPartida(vetQtdInim[fase], fase+1, vetTempEspera[fase], janela.delta_time(), fase)
            inim.MoveInimigos(inimigos, player,150, 35, janela.delta_time())
            inim.AtiraInimigo(inimigos, player, janela, fase)
            tiroInimigos, z1, z2 = inim.MovimentaBalas(janela.delta_time(), janela)
            inim.VerificaMorteInimigos(inimigos, fase)
            inim.ColisorInimigo(inimigos, player)
            inim.ColBalasComPlayer(player, ricochete)
            inim.AnimandoInimigos(janela.delta_time())
            

            play.Atirar(rato, janela.delta_time())
            play.AnimandoPlayer(janela.delta_time())
            play.MovimentaBalas(janela.delta_time(), janela)
            play.ColBalasInimigos(inimigos)
            play.Derrota(rato, janela)
            play.Vitoria(rato, janela, fase)



            play.DesenhaTela(janela, inimigos, tiroInimigos, z1, z2, fase)
            if(play.PassaFase()):
                fase += 1
                play.ReiniciaParametroPassaFase()
            if(play.VoltaTelaInicial()):
                modoJogo = 0
            
            
            
        if(teclado.key_pressed("j")):
            jump.draw()
        janela.update()

    
if __name__ == "__main__":
    main()
