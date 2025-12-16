"""
MAIN.PY - Loop Principal do Jogo
=================================
Este é o coração do jogo: inicializa o Pygame e roda o game loop.

📚 CONCEITOS IMPORTANTES:
--------------------------
1. GAME LOOP: O padrão Update-Draw que roda continuamente
   - Input: Captura teclas/eventos
   - Update: Atualiza estado do jogo (física, IA, colisões)
   - Draw: Desenha tudo na tela
   
2. DELTA TIME: Tempo entre frames (torna o jogo independente do FPS)
   
3. FPS (Frames Per Second): Quantas vezes o loop roda por segundo

📚 Referências da Documentação Oficial:
-----------------------------------------
- pygame.init(): https://www.pygame.org/docs/ref/pygame.html#pygame.init
- pygame.display: https://www.pygame.org/docs/ref/display.html
- pygame.time.Clock: https://www.pygame.org/docs/ref/time.html#pygame.time.Clock
- pygame.event: https://www.pygame.org/docs/ref/event.html
- Game Loop Pattern: https://www.pygame.org/wiki/tutorials
"""

import pygame
import sys

# TODO: Importe as configurações do arquivo config.py
# Dica: from game.config import *
# Ou melhor: import game.config as cfg (e usar cfg.SCREEN_WIDTH, etc)


# TODO: Importe a classe Player quando ela estiver pronta
# from game.player import Player


def main():
    """
    Função principal que inicializa e roda o jogo.
    """
    
    # =========================================================================
    # INICIALIZAÇÃO
    # =========================================================================
    # TODO: Inicialize o Pygame
    # 📚 Documentação: https://www.pygame.org/docs/ref/pygame.html#pygame.init
    # Dica: pygame.init()
    
    
    # TODO: Crie a janela do jogo
    # 📚 Documentação: https://www.pygame.org/docs/ref/display.html#pygame.display.set_mode
    # Dica: screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    screen = None
    
    # TODO: Defina o título da janela
    # 📚 Documentação: https://www.pygame.org/docs/ref/display.html#pygame.display.set_caption
    
    
    # TODO: Crie o relógio para controlar FPS
    # 📚 Documentação: https://www.pygame.org/docs/ref/time.html#pygame.time.Clock
    # Dica: clock = pygame.time.Clock()
    clock = None
    
    
    # =========================================================================
    # CRIAR OBJETOS DO JOGO
    # =========================================================================
    # TODO: Instancie o jogador
    # Dica: player = Player(x=100, y=100)
    # (Por enquanto, comente isso até criar a classe Player)
    
    
    # TODO: Crie uma lista de plataformas temporária para testar
    # 📚 Documentação: https://www.pygame.org/docs/ref/rect.html
    # Exemplo: platforms = [pygame.Rect(0, 550, 800, 50)]  # Chão
    platforms = []
    
    
    # =========================================================================
    # GAME LOOP
    # =========================================================================
    running = True
    
    while running:
        # =====================================================================
        # 1. CALCULAR DELTA TIME
        # =====================================================================
        # TODO: Use clock.tick(FPS) para limitar FPS e obter delta time
        # 📚 Documentação: https://www.pygame.org/docs/ref/time.html#pygame.time.Clock.tick
        # Dica: dt = clock.tick(FPS) / 1000.0  # Converte ms para segundos
        dt = 0
        
        
        # =====================================================================
        # 2. PROCESSAR EVENTOS (Input)
        # =====================================================================
        # TODO: Itere pelos eventos do Pygame
        # 📚 Documentação: https://www.pygame.org/docs/ref/event.html#pygame.event.get
        # Exemplo:
        # for event in pygame.event.get():
        #     if event.type == pygame.QUIT:
        #         running = False
        
        
        # TODO: Capture teclas pressionadas (para movimento contínuo)
        # 📚 Documentação: https://www.pygame.org/docs/ref/key.html#pygame.key.get_pressed
        # Dica: keys = pygame.key.get_pressed()
        
        
        # =====================================================================
        # 3. UPDATE (Atualizar estado do jogo)
        # =====================================================================
        # TODO: Atualize o jogador
        # Dica: player.update(dt, keys, platforms)
        
        
        # =====================================================================
        # 4. DRAW (Desenhar na tela)
        # =====================================================================
        # TODO: Limpe a tela com uma cor de fundo
        # 📚 Documentação: https://www.pygame.org/docs/ref/surface.html#pygame.Surface.fill
        # Dica: screen.fill(SKY_BLUE)
        
        
        # TODO: Desenhe as plataformas
        # 📚 Documentação: https://www.pygame.org/docs/ref/draw.html#pygame.draw.rect
        # Exemplo:
        # for platform in platforms:
        #     pygame.draw.rect(screen, GROUND_BROWN, platform)
        
        
        # TODO: Desenhe o jogador
        # Dica: player.draw(screen)
        
        
        # TODO: Atualize a tela (flip = mostra tudo que foi desenhado)
        # 📚 Documentação: https://www.pygame.org/docs/ref/display.html#pygame.display.flip
        # Dica: pygame.display.flip()
        
    
    # =========================================================================
    # ENCERRAMENTO
    # =========================================================================
    # TODO: Encerre o Pygame corretamente
    # pygame.quit()
    # sys.exit()


# Ponto de entrada do programa
if __name__ == "__main__":
    main()
