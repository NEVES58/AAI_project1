# Modelo 0 — Sistema de produção

## 1. Perceções

- `frente_livre`: a casa imediatamente à frente é transitável.
- `direita_livre`: a casa imediatamente à direita é transitável.
- `esquerda_livre`: a casa imediatamente à esquerda é transitável.
- `tras_livre`: a casa imediatamente atrás é transitável.


## 2. Ações

- `mover_frente`: avançar uma casa, mantendo a direção atual.
- `mover_direita`: avançar para a casa à direita e passar a seguir nessa direção.
- `mover_esquerda`: avançar para a casa à esquerda e passar a seguir nessa direção.
- `mover_tras`: avançar para a casa atrás e inverter a direção.

## 3. Sistema de produção


| Ordem | Condições | Ação |
|---:|---|---|
| 1 | `frente_livre` | `mover_frente` |
| 2 | `¬frente_livre ∧ direita_livre` | `mover_direita` |
| 3 | `¬frente_livre ∧ ¬direita_livre ∧ esquerda_livre` | `mover_esquerda` |
| 4 | `¬frente_livre ∧ ¬direita_livre ∧ ¬esquerda_livre ∧ tras_livre` | `mover_tras` |

## Registo do Modelo 0

- **Limitações observadas:**
  - Só verifica se as casas adjacentes estão bloqueadas por paredes; não usa informação sobre bolinhas ou fantasmas.
  - Avança sempre que a frente está livre e só escolhe outra direção quando encontra uma parede. Como não memoriza as casas visitadas nem procura um objetivo, pode repetir percursos; nas partidas observadas, repetiu o percurso na zona superior.
  - Não evita fantasmas. Uma colisão com um fantasma não assustado termina a partida.
- **Propriedade:** a ação do Pac-Man é determinística para o mesmo estado; a aleatoriedade dos fantasmas é controlada pelas seeds da avaliação, para esta experiencia com range=1 o pacman apenas têm observabilidade das casas à sua volta.
- **Condições da avaliação:** 100 partidas, mapa `originalClassic.txt`, seeds 1–100, políticas de fantasmas do TP1.
- **Resultados:** pontuação média de 74,37; desvio padrão de 16,895; 0/100 vitórias; win rate de 0,0%.


