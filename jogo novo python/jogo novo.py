import tkinter as tk
import random


LARGURA = 400
ALTURA = 600
VELOCIDADE_INICIAL = 6


class JogoCorrida:
    def __init__(self, master):
        self.master = master
        self.master.title("Game Tech - Corrida de Carros")
        self.master.resizable(False, False)

        self.canvas = tk.Canvas(master, width=LARGURA, height=ALTURA, bg="gray")
        self.canvas.pack()

        self.carro_jogador = self.canvas.create_rectangle(170, 500, 230, 580, fill="blue")

        self.obstaculos = []
        self.velocidade = VELOCIDADE_INICIAL

        self.pontos = 0
        self.pontuacao_texto = self.canvas.create_text(10, 10, anchor="nw", text=f"Pontos: {self.pontos}", font=("Arial", 16), fill="white")

        self.criar_obstaculo()

        self.master.bind("<Left>", self.mover_esquerda)
        self.master.bind("<Right>", self.mover_direita)

        self.jogo_ativo = True

        self.jogo_loop()

    def criar_obstaculo(self):
        x = random.choice([50, 150, 250, 350])
        obstaculo = self.canvas.create_rectangle(x, -100, x + 60, -40, fill="red")
        self.obstaculos.append(obstaculo)

    def mover_esquerda(self, event):
        if not self.jogo_ativo:
            return
        pos = self.canvas.coords(self.carro_jogador)
        if pos[0] > 0:
            self.canvas.move(self.carro_jogador, -50, 0)

    def mover_direita(self, event):
        if not self.jogo_ativo:
            return
        pos = self.canvas.coords(self.carro_jogador)
        if pos[2] < LARGURA:
            self.canvas.move(self.carro_jogador, 50, 0)

    def jogo_loop(self):
        if not self.jogo_ativo:
            return

        for obstaculo in self.obstaculos:
            self.canvas.move(obstaculo, 0, self.velocidade)
            pos_obst = self.canvas.coords(obstaculo)
            pos_carro = self.canvas.coords(self.carro_jogador)

            if self.colidiu(pos_carro, pos_obst):
                self.game_over()
                return

            if pos_obst[1] > ALTURA:
                self.canvas.delete(obstaculo)
                self.obstaculos.remove(obstaculo)
                self.criar_obstaculo()
                self.pontos += 1
                self.velocidade += 2.0
                self.canvas.itemconfig(self.pontuacao_texto, text=f"Pontos: {self.pontos}")

        self.master.after(30, self.jogo_loop)

    def colidiu(self, pos1, pos2):
        # pos = [x1, y1, x2, y2]
        return not (pos1[2] < pos2[0] or pos1[0] > pos2[2] or pos1[3] < pos2[1] or pos1[1] > pos2[3])

    def game_over(self):
        self.jogo_ativo = False
        self.canvas.create_text(LARGURA//2, ALTURA//2, text="Fim de jogo!", font=("Arial", 30), fill="yellow")
        self.canvas.create_text(LARGURA//2, ALTURA//2 + 40, text=f"Pontuação final: {self.pontos}", font=("Arial", 20), fill="white")

if __name__ == "__main__":
    root = tk.Tk()
    jogo = JogoCorrida(root)
    root.mainloop()

    # Mudar o carro para uma imagem de um carro de cima
    # Sistema de upgrade com uma loja de pontos
    # Fases e niveis de dificuldade com estrelas se fazer no facil ganha 1 estrela, normal 2 estrelas e dificil 3 estrelas
    # interface com um painel de inicio, loja, um botão de rese
