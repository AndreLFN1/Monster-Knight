# CHECKPOINT - Estado Técnico do Projeto

## 📊 Status Atual: SETUP INICIAL
**Última atualização**: 2025-12-15

## 🎯 Decisões de Design

### Arquitetura Escolhida
- **Padrão**: Orientação a Objetos simples com classes para entidades
- **Estrutura de pastas**: Modular (game/ separado de main.py)
- **Gráficos iniciais**: Retângulos coloridos (pygame.draw.rect)
- **Progressão**: Sistema de upgrades que destravam mecânicas/áreas

### Mecânicas Confirmadas
1. ✅ **Plataforma 2D** - Movimento horizontal + pulo + gravidade
2. ✅ **Combate corpo-a-corpo** - Espadas com hitbox
3. ✅ **Sistema de coleta** - Recursos dropados por inimigos e espalhados pelo mapa
4. ✅ **Upgrades** - Botas (pulo), espadas (dano), velocidade
5. ✅ **Inimigos** - IA de patrulha, perseguição, ataque

### Escopo Definido (MVP)
- 1 fase pequena/média
- 3 tipos de recursos (ex: moedas, cristais, frutas)
- 3-4 upgrades básicos
- 2-3 tipos de inimigos
- Menu/loja simples
- Sistema de inventário básico (contadores)

## 🔧 Especificações Técnicas

### Configurações Base (config.py)
```python
# Janela
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Pixel Farm Adventure"

# Física
GRAVITY = 0.8
JUMP_SPEED = -15
PLAYER_SPEED = 5

# Combate
PLAYER_ATTACK_RANGE = 40
PLAYER_BASE_DAMAGE = 10
ATTACK_COOLDOWN = 500  # ms

# Cores
SKY_BLUE = (135, 206, 235)
GROUND_BROWN = (139, 69, 19)
PLAYER_GREEN = (0, 255, 0)
ENEMY_RED = (255, 0, 0)
ITEM_GOLD = (255, 215, 0)
```

### Player (player.py)
**Atributos principais**:
- `pos: pygame.Vector2` - Posição
- `velocity: pygame.Vector2` - Velocidade (x, y)
- `rect: pygame.Rect` - Hitbox
- `hp: int` - Vida
- `damage: int` - Dano base
- `speed: int` - Velocidade movimento
- `jump_power: int` - Força do pulo
- `is_grounded: bool` - Se está no chão
- `facing_right: bool` - Direção que olha
- `inventory: dict` - Recursos coletados

**Métodos principais**:
- `update(dt, keys, platforms)` - Atualiza física e input
- `move(keys)` - Processa movimento horizontal
- `jump(keys)` - Processa pulo
- `apply_gravity()` - Aplica gravidade
- `check_collisions(platforms)` - Colisão com plataformas
- `attack()` - Executa ataque
- `draw(screen)` - Renderiza na tela

### Enemy (enemy.py)
**Tipos planejados**:
1. **Slime** - Patrulha, baixo HP, dano baixo
2. **Goblin** - Persegue, HP médio, dano médio
3. **Boss** (opcional) - Parado, muito HP, patterns

**Estados da IA**:
- PATROL - Anda de um lado pro outro
- CHASE - Persegue jogador se próximo
- ATTACK - Ataca se muito próximo
- DEAD - Morto, dropa item

### World (world.py)
**Plataformas**:
- Lista de `pygame.Rect` representando plataformas sólidas
- Colisão básica por AABB (Axis-Aligned Bounding Box)

**Câmera**:
- Segue o jogador com offset
- Limites da fase (não mostra além das bordas)

### Items (items.py)
**Coletáveis**:
- `Coin` - Moeda básica
- `Crystal` - Recurso raro
- `Fruit` - Cura HP

**Upgrades na loja**:
- Jump Boots (50 coins) - +5 jump_power
- Iron Sword (100 coins) - +10 damage
- Speed Boots (75 coins) - +2 speed

## 📋 Ordem de Implementação Recomendada

### FASE 1: Base Funcional (Fazer AGORA)
1. Criar estrutura de pastas
2. `config.py` com constantes
3. `main.py` com game loop básico
4. `player.py` com movimento + física
5. Testar: Ver quadrado verde andando e pulando

### FASE 2: Mundo
6. `world.py` com lista de plataformas
7. Adicionar colisão player <-> plataformas
8. Testar: Jogador não cai através do chão

### FASE 3: Combate Básico
9. Adicionar método `attack()` no Player
10. Criar hitbox da espada (rect temporário)
11. Criar `enemy.py` com inimigo parado
12. Implementar detecção espada -> inimigo
13. Testar: Bater no inimigo, ele perde HP e morre

### FASE 4: IA e Movimento Inimigo
14. Estado PATROL no inimigo
15. Estado CHASE (detecta jogador próximo)
16. Inimigo causa dano no player
17. Testar: Inimigo persegue e ataca

### FASE 5: Coleta
18. `items.py` com classe Item
19. Spawnar itens no mapa
20. Player coleta ao colidir
21. Mostrar inventário na tela
22. Testar: Coletar itens, ver contador subir

### FASE 6: Upgrades
23. `ui.py` com menu de loja
24. Sistema de compra
25. Aplicar upgrades no player
26. Testar: Comprar upgrade, sentir diferença

### FASE 7: Polish
27. Tela de título
28. Game over
29. Reiniciar
30. Melhorar visuais

## 🔑 Code Patterns a Usar

### Game Loop (main.py)
```python
while running:
    dt = clock.tick(FPS) / 1000  # Delta time em segundos

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update
    keys = pygame.key.get_pressed()
    player.update(dt, keys, platforms)
    for enemy in enemies:
        enemy.update(dt, player)

    # Draw
    screen.fill(SKY_BLUE)
    world.draw(screen)
    player.draw(screen)
    for enemy in enemies:
        enemy.draw(screen)

    pygame.display.flip()
```

### Colisão Simples (AABB)
```python
def check_collision(rect1, rect2):
    return rect1.colliderect(rect2)
```

### Física Básica
```python
# Gravidade
velocity.y += GRAVITY

# Aplicar velocidade
pos.x += velocity.x
pos.y += velocity.y

# Limitar velocidade de queda (terminal velocity)
if velocity.y > MAX_FALL_SPEED:
    velocity.y = MAX_FALL_SPEED
```

## 🎯 Próximos Passos Imediatos

1. **Usuário cria estrutura de pastas**
2. **Instala pygame**: `pip install pygame`
3. **Começamos pelo config.py**: Definir constantes
4. **Criamos main.py**: Loop básico funcionando
5. **Implementamos Player**: Ver personagem na tela

## 🤝 Como Retomar

Quando o usuário voltar:
1. Verificar o que está feito (checar arquivos existentes)
2. Perguntar onde parou ou o que quer fazer agora
3. Consultar este checkpoint para contexto técnico
4. Seguir a ordem de implementação recomendada
5. Codar junto, explicando conceitos conforme avança

## 💬 Preferências do Usuário
- ✅ Quer codar com "mão na massa"
- ✅ Prefere criar estrutura ele mesmo
- ✅ Quer entender o que está fazendo
- ✅ Gosta de RPG, fazendinha, upgrades
- ✅ Quer adicionar ao portfólio

## 🎨 Estilo de Código
- Comentários em português (usuário é brasileiro)
- Código limpo e legível
- Nome de variáveis descritivos
- Classes bem organizadas
- Começar simples, evoluir gradualmente

---

**Estado**: Pronto para começar a implementação!
**Próximo arquivo a criar**: `game/config.py`
