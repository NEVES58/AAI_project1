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

-------------------------------------------------------------------------------------------------------------------------
-------------------------------------------------------------------------------------------------------------------------
-------------------------------------------------------------------------------------------------------------------------

# Modelo 1 — Sistema de produção

## 1. Perceções

- `fantastama (d)`: há um fantasma a menos de 4 casas em linha reta e sem paredes pelo meio na direção 'd'
- `visto`: direção em que observa um fantasma, se houverem vários usa o primeiro pela ordem defenida (cima, baixo, esquerda, direita), caso não exista nenhum fica com o valor de 'Nenhum'
- `livre (d)`: a casa seguinte na direção 'd' é transitável.
- `atual`: a direção em que o Pac-Man se está a mover.
- `atras`: direção oposta à direção atual.


## 2. Ações

- `mover(d)`: avançar na direção d e continuar nessa direção.
- `fugir`: avançar na diração oposta à direção do fantasma observado.
- `seguir_em_frente`: 'mover(atual)'
- `virar`: mover(d) com a primeira direção 'd' livre diferente de atrás. So quando entra num beco sem saida é que opta por mover na direção para trás.


## 3. Sistema de produção


| Ordem | Condições | Ação |
|---:|---|---|
| 1 | `visto ≠ nenhum ∧ livre(oposta(visto))`| `fugir` |
| 2 | `¬R1 ∧ livre(atual) ∧ atual ≠ visto` | `seguir_em_frente` |
| 3 | `¬R1 ∧ ¬R2` | `virar` |


## Registo do Modelo 1

- **Limitações observadas:**
  - Só observa o fantasma em linha reta a menos de 4 casas sem paredes, se ele aparecer numa interseção de caminhos a menos de 4 casas não o deteta com a devida distancia pretendida.
  - Não tem como ação procurar bolinhas, uma vez que não há memoria pode andar em circulos em zonas que já não há bolinhas.
- **Propriedade:** a ação do Pac-Man é determinística para o mesmo estado; a aleatoriedade dos fantasmas é controlada pelas seeds da avaliação, para esta experiencia com range=4 o pacman apenas têm observabilidade das casas à sua volta.
- **Condições da avaliação:** 100 partidas, mapa `originalClassic.txt`, seeds 1–100, políticas de fantasmas do TP1.
- **Resultados:** pontuação média de 89.08; desvio padrão de 27.211; 0/100 vitórias; win rate de 0,0%.


---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Modelo 2 — Sistema de produção

## 1. Perceções

- `fantastama (d)`: há um fantasma a menos de 4 casas em linha reta e sem paredes pelo meio na direção 'd'.
- `visto`: direção em que observa um fantasma, se houverem vários usa o primeiro pela ordem defenida (cima, baixo, esquerda, direita), caso não exista nenhum fica com o valor de 'Nenhum'.
- `bolinha (d)`: existe uma bolinha ou uma Power Pellet na casa seguinte na direção 'd'.
- `livre (d)`: a casa seguinte na direção 'd' é transitável.
- `atual`: a direção em que o Pac-Man se está a mover.
- `atras`: direção oposta à direção atual.


## 2. Ações

- `mover(d)`: avançar na direção d e continuar nessa direção.
- `fugir`: avançar na diração oposta à direção do fantasma observado.
- `seguir_bolinha`: 'mover (d)' com 'd' na primeira direção que esteja 'livre (d)', tenha 'bolinha(d)' e que não se observe 'visto'
- `seguir_em_frente`: 'mover(atual)'
- `virar`: mover(d) com a primeira direção 'd' livre diferente de atrás. So quando entra num beco sem saida é que opta por mover na direção para trás.


## 3. Sistema de produção


| Ordem | Condições | Ação |
|---:|---|---|
| 1 | `visto ≠ nenhum ∧ livre(oposta(visto))`| `fugir` |
| 2 | `¬R1 ∧ ∃d: livre(d) ∧ d ≠ visto ∧ bolinha(d)` | `seguir_bolinha` |
| 3 | `¬R1 ∧ ¬R2 ∧ livre(atual) ∧ atual ≠ visto` | `seguir_em_frente` |
| 4 | `¬R1 ∧ ¬R2 ∧ ¬R3` | `virar` |


## Registo do Modelo 2
- **Limitações observadas:**
  - Só observa o fantasma em linha reta a menos de 2 casas sem paredes, se ele aparecer numa interseção de caminhos a menos de 2 casas não o deteta com a devida distancia pretendida.
  - Quando não tem bolinhas à sua volta as regras que sobram são 'seguir_em_frente' e 'virar', uma vez que o modelo não contém memoria não consegue ter a perseção de onde se encontram as restantes bolinhas.
- **Propriedade:** a ação do Pac-Man é determinística para o mesmo estado; a aleatoriedade dos fantasmas é controlada pelas seeds da avaliação, para esta experiencia com range=4 o pacman apenas têm observabilidade das casas à sua volta.
- **Condições da avaliação:** 100 partidas, mapa `originalClassic.txt`, seeds 1–100, políticas de fantasmas do TP1.
- **Resultados:** pontuação média de 158.06; desvio padrão de 72.061; 0/100 vitórias; win rate de 0,0%.