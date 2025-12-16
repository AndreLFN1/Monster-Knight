"""
PLAYER.PY - Classe do Jogador
==============================
Gerencia o personagem controlado pelo jogador: movimento, física, combate.

CONCEITOS IMPORTANTES:
--------------------------
1. PYGAME.VECTOR2: Vetor 2D para posição e velocidade
   - Facilita cálculos matemáticos (adição, multiplicação, etc)
   - Exemplo: pos = pygame.Vector2(100, 100)
   
2. PYGAME.RECT: Retângulo para hitbox e colisões
   - Atributos úteis: x, y, width, height, top, bottom, left, right
   - Métodos: colliderect(), move(), etc
   
3. FÍSICA BÁSICA:
   - Posição: Onde o objeto está
   - Velocidade: Quanto se move por frame
   - Aceleração: Quanto a velocidade muda (gravidade é uma aceleração)

Referências da Documentação Oficial:
-----------------------------------------
- pygame.Vector2: https://www.pygame.org/docs/ref/math.html#pygame.math.Vector2
- pygame.Rect: https://www.pygame.org/docs/ref/rect.html
- pygame.key: https://www.pygame.org/docs/ref/key.html
"""

import pygame

# TODO: Importe as configurações
# from game.config import *


class Player:
    """
    Classe que representa o jogador.
    """
    
    def __init__(self, x, y):
        """
        Inicializa o jogador.
        
        Args:
            x (int): Posição inicial X
            y (int): Posição inicial Y
        """
        
        # TODO: Crie um pygame.Vector2 para a posição
        # Dica: self.pos = pygame.Vector2(x, y)
        
        # TODO: Crie um pygame.Vector2 para a velocidade
        # Dica: self.velocity = pygame.Vector2(0, 0)
        
        # TODO: Crie um pygame.Rect para o hitbox
        # Dica: self.rect = pygame.Rect(x, y, PLAYER_WIDTH, PLAYER_HEIGHT)
        
        # TODO: Crie variáveis booleanas para estados
        # Dica: self.is_grounded = False
        #       self.facing_right = True
        
        # TODO: Defina atributos como HP, dano, velocidade
        # Dica: self.hp = PLAYER_MAX_HP
        #       self.damage = PLAYER_BASE_DAMAGE
        
        pass
    
    
    def update(self, dt, keys, platforms):
        """
        Atualiza o estado do jogador a cada frame.
        """
        # TODO: Chame os métodos de movimento e física
        pass
    
    
    def move(self, keys):
        """
        Processa movimento horizontal baseado no input.
        """
        # TODO: Verifique se A/D ou SETAS estão pressionadas
        # if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        #     self.velocity.x = -self.speed
        pass
    
    
    def jump(self, keys):
        """
        Processa o pulo.
        """
        # TODO: Só pode pular se estiver no chão
        # if keys[pygame.K_SPACE] and self.is_grounded:
        #     self.velocity.y = self.jump_power
        pass
    
    
    def apply_gravity(self):
        """
        Aplica gravidade ao jogador.
        """
        # TODO: self.velocity.y += GRAVITY
        # TODO: Limite a velocidade de queda
        pass
    
    
    def update_position(self):
        """
        Atualiza a posição baseada na velocidade.
        """
        # TODO: self.pos += self.velocity
        # TODO: Sincronize o rect com a posição
        pass
    
    
    def check_collisions(self, platforms):
        """
        Verifica e resolve colisões com plataformas.
        """
        # TODO: Itere pelas plataformas e verifique colisões
        # if self.rect.colliderect(platform):
        pass
    
    
    def draw(self, screen):
        """
        Desenha o jogador na tela.
        """
        # TODO: pygame.draw.rect(screen, PLAYER_GREEN, self.rect)
        pass
