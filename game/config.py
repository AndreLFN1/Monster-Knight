"""
CONFIGURAÇÕES DO JOGO
=====================
Este arquivo centraliza todas as constantes do jogo.
Facilita ajustes de balanceamento e evita "números mágicos" no código.

📚 Referências:
- Boas práticas: https://www.pygame.org/wiki/tutorials
"""

# =============================================================================
# CONFIGURAÇÕES DE JANELA
# =============================================================================
# TODO: Defina o tamanho da janela do jogo
# Dica: 800x600 é um bom tamanho inicial para testes
SCREEN_WIDTH = 0  # Largura em pixels
SCREEN_HEIGHT = 0  # Altura em pixels
FPS = 0  # Frames por segundo (60 é o padrão para jogos)
TITLE = ""  # Nome que aparece na barra da janela

# =============================================================================
# FÍSICA DO JOGO
# =============================================================================
# TODO: Defina os valores de física
# 📚 Conceito: Gravidade acelera o jogador para baixo a cada frame
# Valores típicos: 0.5 a 1.0 (quanto maior, mais "pesado" o jogo)
GRAVITY = 0.0

# 📚 Conceito: JUMP_SPEED é negativo porque no Pygame Y cresce para BAIXO
# Valores típicos: -12 a -18 (quanto mais negativo, mais alto o pulo)
JUMP_SPEED = 0

# Velocidade de movimento horizontal (pixels por frame)
PLAYER_SPEED = 0

# Velocidade máxima de queda (evita o jogador acelerar infinitamente)
MAX_FALL_SPEED = 0  # Ex: 20

# =============================================================================
# CONFIGURAÇÕES DE COMBATE
# =============================================================================
# TODO: Defina os parâmetros de combate
PLAYER_ATTACK_RANGE = 0  # Alcance da espada em pixels (ex: 40)
PLAYER_BASE_DAMAGE = 0  # Dano inicial do jogador (ex: 10)
ATTACK_COOLDOWN = 0  # Tempo entre ataques em milissegundos (ex: 500)

# =============================================================================
# CORES (formato RGB)
# =============================================================================
# TODO: Defina as cores usando tuplas (R, G, B)
# 📚 Referência: https://www.pygame.org/docs/ref/color.html
# Dica: Use https://www.google.com/search?q=color+picker para escolher cores

# Cores do ambiente
SKY_BLUE = (0, 0, 0)  # Exemplo: (135, 206, 235)
GROUND_BROWN = (0, 0, 0)  # Cor das plataformas
GRASS_GREEN = (0, 0, 0)  # Opcional: para decoração

# Cores das entidades
PLAYER_GREEN = (0, 0, 0)  # Cor do jogador
ENEMY_RED = (0, 0, 0)  # Cor dos inimigos
ITEM_GOLD = (0, 0, 0)  # Cor dos itens coletáveis

# Cores da UI
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
UI_BACKGROUND = (0, 0, 0)  # Fundo dos menus (ex: cinza escuro)

# =============================================================================
# TAMANHOS DAS ENTIDADES
# =============================================================================
# TODO: Defina os tamanhos dos retângulos
# Dica: Comece com tamanhos proporcionais à tela
PLAYER_WIDTH = 0  # Ex: 40
PLAYER_HEIGHT = 0  # Ex: 60 (jogador é mais alto que largo)

ENEMY_WIDTH = 0  # Ex: 40
ENEMY_HEIGHT = 0  # Ex: 40 (inimigos podem ser quadrados)

PLATFORM_HEIGHT = 0  # Ex: 20 (espessura das plataformas)

# =============================================================================
# GAMEPLAY
# =============================================================================
# TODO: Defina parâmetros de gameplay
PLAYER_MAX_HP = 0  # Vida máxima do jogador (ex: 100)
ENEMY_HP = 0  # Vida dos inimigos (ex: 30)
COIN_VALUE = 1  # Quanto vale cada moeda

# 📝 NOTA: Você pode adicionar mais constantes conforme o projeto cresce!
# Exemplos futuros: velocidade de inimigos, alcance de detecção, etc.
