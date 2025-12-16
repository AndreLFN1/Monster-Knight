# Guia de Estudos - Pygame

## 📚 Documentação Oficial por Tópico

### 1. Inicialização e Configuração
- **pygame.init()**: https://www.pygame.org/docs/ref/pygame.html#pygame.init
- **pygame.display.set_mode()**: https://www.pygame.org/docs/ref/display.html#pygame.display.set_mode
- **pygame.display.set_caption()**: https://www.pygame.org/docs/ref/display.html#pygame.display.set_caption

### 2. Game Loop e Timing
- **pygame.time.Clock**: https://www.pygame.org/docs/ref/time.html#pygame.time.Clock
- **Clock.tick()**: https://www.pygame.org/docs/ref/time.html#pygame.time.Clock.tick
- **Delta Time**: https://www.pygame.org/wiki/FixedTimestep

### 3. Input (Teclado e Mouse)
- **pygame.event.get()**: https://www.pygame.org/docs/ref/event.html#pygame.event.get
- **pygame.key.get_pressed()**: https://www.pygame.org/docs/ref/key.html#pygame.key.get_pressed
- **Lista de teclas (K_a, K_SPACE, etc)**: https://www.pygame.org/docs/ref/key.html

### 4. Desenho e Renderização
- **pygame.Surface.fill()**: https://www.pygame.org/docs/ref/surface.html#pygame.Surface.fill
- **pygame.draw.rect()**: https://www.pygame.org/docs/ref/draw.html#pygame.draw.rect
- **pygame.draw (círculos, linhas, etc)**: https://www.pygame.org/docs/ref/draw.html
- **pygame.display.flip()**: https://www.pygame.org/docs/ref/display.html#pygame.display.flip

### 5. Geometria e Colisões
- **pygame.Rect**: https://www.pygame.org/docs/ref/rect.html
- **Rect.colliderect()**: https://www.pygame.org/docs/ref/rect.html#pygame.Rect.colliderect
- **pygame.Vector2**: https://www.pygame.org/docs/ref/math.html#pygame.math.Vector2

### 6. Cores
- **pygame.Color**: https://www.pygame.org/docs/ref/color.html
- **Formato RGB**: Tuplas (R, G, B) onde cada valor é 0-255

---

## 🎓 Conceitos de Game Development

### Game Loop (Loop Principal)
```
while game_running:
    1. Processar input (teclas, mouse, eventos)
    2. Atualizar estado (física, IA, colisões)
    3. Desenhar tudo na tela
    4. Controlar FPS (frames por segundo)
```

### Delta Time
- **O que é**: Tempo decorrido entre o frame atual e o anterior
- **Por que usar**: Torna o jogo independente do FPS
- **Como usar**: Multiplicar movimentos por `dt`
  ```python
  # Sem delta time (movimento depende do FPS)
  pos.x += 5
  
  # Com delta time (movimento é consistente)
  pos.x += 5 * dt
  ```

### Física Básica
```
Posição = Posição + Velocidade
Velocidade = Velocidade + Aceleração

Exemplo com gravidade:
- Gravidade é aceleração constante para baixo
- velocity.y += GRAVITY (a cada frame)
- pos.y += velocity.y (a cada frame)
```

### Sistema de Coordenadas no Pygame
```
    0,0 -----> X (aumenta para direita)
     |
     |
     v
     Y (aumenta para BAIXO!)
     
IMPORTANTE: Y cresce para BAIXO (diferente de matemática tradicional)
- Valores negativos de Y vão para CIMA
- Valores positivos de Y vão para BAIXO
```

### Colisão AABB (Axis-Aligned Bounding Box)
- **O que é**: Colisão entre retângulos alinhados aos eixos
- **Como funciona**: Verifica se há sobreposição em X E em Y
- **Pygame facilita**: `rect1.colliderect(rect2)` faz tudo automaticamente

---

## 📖 Tutoriais Recomendados

### Oficiais do Pygame
1. **Introdução ao Pygame**: https://www.pygame.org/wiki/GettingStarted
2. **Tutorial de Chimp**: https://www.pygame.org/docs/tut/ChimpLineByLine.html
3. **Como fazer um jogo de plataforma**: https://www.pygame.org/wiki/2DPlatformer

### Conceitos Importantes
- **Sprites**: https://www.pygame.org/docs/tut/SpriteIntro.html
- **Como mover objetos**: https://www.pygame.org/wiki/2DMoveUpdate
- **Camera/Scroll**: https://www.pygame.org/wiki/2DMoveCameraFollowPlayer

---

## 🔧 Ordem de Implementação Sugerida

### Passo 1: Janela e Game Loop
- [ ] Criar janela que abre e fecha
- [ ] Game loop funcionando
- [ ] Fundo colorido aparecendo
- [ ] FPS controlado

### Passo 2: Desenhar Algo
- [ ] Desenhar um retângulo na tela
- [ ] Fazer o retângulo se mover com teclas
- [ ] Entender sistema de coordenadas

### Passo 3: Classe Player
- [ ] Criar classe com posição
- [ ] Desenhar o player
- [ ] Movimento horizontal

### Passo 4: Física Básica
- [ ] Adicionar gravidade
- [ ] Player cai
- [ ] Criar chão
- [ ] Colisão com chão

### Passo 5: Pulo
- [ ] Detectar tecla de pulo
- [ ] Aplicar velocidade negativa em Y
- [ ] Só pular se estiver no chão

### Passo 6: Plataformas
- [ ] Lista de plataformas
- [ ] Colisão com múltiplas plataformas
- [ ] Player pode ficar em cima de qualquer plataforma

---

## 💡 Dicas de Debugging

### Visualizar Hitboxes
```python
# Desenhe os retângulos de colisão para ver onde estão
pygame.draw.rect(screen, (255, 0, 0), player.rect, 2)  # 2 = apenas borda
```

### Print de Valores
```python
# Mostre valores importantes no console
print(f"Posição: {player.pos}, Velocidade: {player.velocity}")
```

### Começar Simples
- Use cores sólidas antes de adicionar sprites
- Teste uma mecânica de cada vez
- Comente código que não está funcionando

---

## 🎯 Checklist de Primeira Implementação

- [ ] Pygame instalado (`pip install pygame`)
- [ ] config.py preenchido com valores
- [ ] main.py com game loop básico
- [ ] Janela abre e fecha corretamente
- [ ] Player aparece na tela
- [ ] Player se move com A/D
- [ ] Gravidade funciona
- [ ] Player colide com chão
- [ ] Player pode pular com ESPAÇO

Quando tudo isso funcionar, você tem uma base sólida! 🚀
