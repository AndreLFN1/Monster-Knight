# Pixel Farm Adventure - Guia do Projeto

## 📋 Visão Geral

Jogo de plataforma 2D com elementos de RPG, coleta de recursos, combate e sistema de upgrades.

## 🎯 Objetivos do Projeto

- Aprender Pygame na prática
- Criar algo completo para o portfólio
- Implementar sistemas fundamentais de jogos

## 🎮 Mecânicas Principais

1. **Movimento**: Andar (esquerda/direita), pular, gravidade
2. **Combate**: Atacar inimigos com espada
3. **Coleta**: Pegar recursos (frutas, minérios)
4. **Progressão**: Comprar upgrades com recursos coletados
5. **Inimigos**: Monstros com IA básica de patrulha

## 📁 Estrutura de Arquivos Esperada

```
pygame/
├── PROJECT_GUIDE.md          # Este arquivo
├── main.py                   # Loop principal do jogo
├── game/
│   ├── __init__.py
│   ├── config.py             # Configurações (cores, tamanhos, etc)
│   ├── player.py             # Classe do jogador
│   ├── enemy.py              # Classe dos inimigos
│   ├── items.py              # Recursos e coletáveis
│   ├── world.py              # Fase/plataformas
│   └── ui.py                 # Interface (inventário, loja)
└── assets/
    ├── images/               # Sprites (por enquanto usaremos retângulos)
    └── sounds/               # Sons (opcional)
```

## ✅ Progresso Atual

### Fase 1: Setup e Movimento ⏳ EM ANDAMENTO
- [ ] Estrutura de pastas criada
- [ ] Configurações básicas definidas
- [ ] Janela do jogo abrindo
- [ ] Personagem visível na tela
- [ ] Movimento horizontal (A/D ou setas)
- [ ] Sistema de pulo e gravidade
- [ ] Colisão com o chão

### Fase 2: Plataformas e Mundo 🔜 PRÓXIMO
- [ ] Classe de plataformas
- [ ] Colisão com plataformas
- [ ] Câmera seguindo o jogador
- [ ] Fase simples montada

### Fase 3: Combate 🔜
- [ ] Sistema de ataque do jogador
- [ ] Hitbox da espada
- [ ] Inimigo básico (parado)
- [ ] Sistema de HP
- [ ] Inimigo morre ao levar dano

### Fase 4: IA e Comportamento 🔜
- [ ] Inimigo patrulha área
- [ ] Inimigo detecta jogador
- [ ] Inimigo causa dano ao jogador
- [ ] Drop de recursos ao morrer

### Fase 5: Coleta e Recursos 🔜
- [ ] Itens coletáveis no mapa
- [ ] Sistema de inventário
- [ ] Contadores na tela
- [ ] Som/feedback ao coletar

### Fase 6: Upgrades e Progressão 🔜
- [ ] Menu de loja/upgrades
- [ ] Sistema de compra
- [ ] Upgrades funcionais:
  - [ ] Botas (pulo mais alto)
  - [ ] Espada melhor (mais dano)
  - [ ] Velocidade de movimento
- [ ] Áreas bloqueadas por upgrades

### Fase 7: Polish e Finalização 🔜
- [ ] Tela de título
- [ ] Game over / vitória
- [ ] Reiniciar jogo
- [ ] Melhorar visuais
- [ ] Adicionar sons (opcional)

## 🔧 Tecnologias
- **Python 3.x**
- **Pygame** - `pip install pygame`

## 💡 Conceitos que Você Vai Aprender

### Programação
- Classes e Orientação a Objetos
- Listas e gerenciamento de grupos
- Detecção de colisão (AABB)
- Máquina de estados simples
- Vetores e física básica

### Game Dev
- Game loop (Update/Draw)
- Delta time
- Sprites e renderização
- Input handling
- Camera/viewport
- Tile-based design (opcional)

## 🚀 Como Começar

### 1. Criar a Estrutura
```bash
mkdir -p game assets/images assets/sounds
touch main.py
touch game/__init__.py game/config.py game/player.py
```

### 2. Instalar Pygame
```bash
pip install pygame
```

### 3. Começar pelo `config.py`
Defina constantes como tamanho da janela, cores, velocidades, etc.

### 4. Criar o `main.py`
Loop principal com inicialização do Pygame, game loop, e controle de FPS.

### 5. Implementar `player.py`
Classe Player com movimento, física e desenho na tela.

## 📝 Notas Importantes

- **Comece SIMPLES**: Primeiro faça funcionar, depois deixe bonito
- **Um sistema por vez**: Não tente fazer tudo junto
- **Teste constantemente**: Rode o jogo após cada mudança
- **Use retângulos**: Não precisa de sprites fancy no início
- **Commit frequente**: Se usar Git, commite pequenas vitórias

## 🎨 Paleta de Cores Sugerida (pode mudar)
- Fundo: `(135, 206, 235)` - Azul céu
- Chão: `(139, 69, 19)` - Marrom terra
- Jogador: `(0, 255, 0)` - Verde
- Inimigo: `(255, 0, 0)` - Vermelho
- Item: `(255, 215, 0)` - Dourado

## 🐛 Troubleshooting Comum
- **Pygame não instala**: Use `python -m pip install pygame`
- **Jogo muito rápido/lento**: Implemente delta time
- **Colisão estranha**: Verifique ordem de update vs colisão
- **Personagem atravessa chão**: Ajuste a física do pulo

## 📚 Recursos Úteis
- [Documentação Pygame](https://www.pygame.org/docs/)
- [Pygame Zero para iniciantes](https://pygame-zero.readthedocs.io/)
- [Game Programming Patterns](https://gameprogrammingpatterns.com/)

---

## 🔄 Para Continuar a Sessão
Quando voltar, me mostre este arquivo e diga:
1. O que você já completou
2. Onde está travado (se estiver)
3. O que quer implementar agora

Vou te ajudar a codar cada parte! 🚀
