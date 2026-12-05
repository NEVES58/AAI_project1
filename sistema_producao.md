# Modelo 0 — Sistema de produção

## 0. Descrição do Modelo

- Este modelo verifica se a casa seguinte está livre. Se encontrar uma parede, muda para outra direção disponível, seguindo a prioridade definida nas regras.


## 1. Perceções

- `frente_livre`: a casa adjacente na direção atual do Pac-Man é transitável.
- `direita_livre`: a casa adjacente à direita, relativamente à direção atual do Pac-Man, é transitável.
- `esquerda_livre`: a casa adjacente à esquerda, relativamente à direção atual do Pac-Man, é transitável.
- `tras_livre`: a casa adjacente atrás do Pac-Man, na direção oposta à atual, é transitável.

Uma casa é transitável quando não contém uma parede e está dentro dos limites do mapa. O modelo não observa fantasmas nem bolinhas.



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
- **Propriedade:** a ação do Pac-Man é determinística para o mesmo estado; a aleatoriedade dos fantasmas é controlada pelas seeds da avaliação. O modelo considera apenas se as casas adjacentes são transitáveis e não deteta fantasmas nem bolinhas.
- **Condições da avaliação:** 100 partidas, mapa `originalClassic.txt`, seeds 1–100, políticas de fantasmas do TP1.
- **Resultados:** pontuação média de 74,37; desvio padrão de 16,895; 0/100 vitórias; win rate de 0,0%.

-------------------------------------------------------------------------------------------------------------------------
-------------------------------------------------------------------------------------------------------------------------
-------------------------------------------------------------------------------------------------------------------------

# Modelo 1 — Sistema de produção

## 0. Descrição do Modelo

- Este modelo tenta afastar-se de um fantasma detetado; se não o conseguir, segue em frente ou muda de direção quando necessário.


## 1. Perceções

- `fantasma_acima`, `fantasma_abaixo`, `fantasma_à_esquerda` e `fantasma_à_direita`: cada perceção indica se há um fantasma vivo na respetiva direção, na mesma linha ou coluna e sem paredes pelo meio. São verificadas quatro posições: a casa do Pac-Man e até três casas seguintes. Fantasmas assustados também são detetados.
- `visto`: direção do primeiro fantasma detetado, seguindo a ordem cima, baixo, esquerda, direita. Se nenhum for detetado, o valor é `Nenhum`.
- `livre(d)`: indica se a casa adjacente na direção `d` é transitável, isto é, se não tem parede e está dentro dos limites do mapa.
- `frente_livre`, `direita_livre`, `esquerda_livre` e `tras_livre`: indicam se a casa adjacente em cada direção relativa à orientação do Pac-Man é transitável.
- `atual`: direção em que o Pac-Man se está a mover.
- `atras`: direção oposta a `atual`.


## 2. Ações

- `mover(d)`: avançar para a casa adjacente na direção `d` e passar a seguir nessa direção.
- `fugir`: avançar para a casa adjacente na direção oposta à do fantasma observado (`visto`) e passar a seguir nessa direção.
- `mover_frente`: avançar uma casa na direção atual, mantendo essa direção.
- `mover_direita`: avançar para a casa adjacente à direita, relativamente à direção atual, e passar a seguir nessa direção.
- `mover_esquerda`: avançar para a casa adjacente à esquerda, relativamente à direção atual, e passar a seguir nessa direção.
- `mover_tras`: avançar para a casa adjacente atrás do Pac-Man e inverter a direção.


## 3. Sistema de produção

As regras são avaliadas por ordem; executa-se a primeira cuja condição seja verdadeira. Para simplificar a escrita, `sem_fuga` significa `visto = Nenhum ∨ ¬livre(oposta(visto))`, e `frente_nao_escolhida` significa `¬(frente_livre ∧ atual ≠ visto)`.

| Ordem | Condições | Ação |
|---:|---|---|
| 1 | `visto ≠ Nenhum ∧ livre(oposta(visto))` | `fugir` |
| 2 | `sem_fuga ∧ ¬frente_nao_escolhida` | `mover_frente` |
| 3 | `sem_fuga ∧ frente_nao_escolhida ∧ direita_livre` | `mover_direita` |
| 4 | `sem_fuga ∧ frente_nao_escolhida ∧ ¬direita_livre ∧ esquerda_livre` | `mover_esquerda` |
| 5 | `sem_fuga ∧ frente_nao_escolhida ∧ ¬direita_livre ∧ ¬esquerda_livre ∧ tras_livre` | `mover_tras` |


## Registo do Modelo 1

- **Limitações observadas:**
  - Só verifica fantasmas na mesma linha ou coluna, na casa atual e até três casas seguintes, sem paredes pelo meio; não deteta um fantasma que esteja perto numa direção diagonal ou numa interseção.
  - Não tem como ação procurar bolinhas, uma vez que não há memoria pode andar em circulos em zonas que já não há bolinhas.
- **Propriedade:** a ação do Pac-Man é determinística para o mesmo estado; a aleatoriedade dos fantasmas é controlada pelas seeds da avaliação. A perceção de fantasmas usa alcance 4, incluindo a casa atual e até três casas seguintes em linha reta, sem paredes pelo meio.
- **Condições da avaliação:** 100 partidas, mapa `originalClassic.txt`, seeds 1–100, políticas de fantasmas do TP1.
- **Resultados:** pontuação média de 89.08; desvio padrão de 27.211; 0/100 vitórias; win rate de 0,0%.


---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Modelo 2 — Sistema de produção

## 0. Descrição do Modelo

- Este modelo tenta afastar-se de um fantasma detetado; caso contrário, procura uma bolinha próxima, segue em frente ou muda de direção quando necessário.


## 1. Perceções

- `fantasma_acima`, `fantasma_abaixo`, `fantasma_à_esquerda` e `fantasma_à_direita`: cada perceção indica se há um fantasma vivo na respetiva direção, na mesma linha ou coluna e sem paredes pelo meio. São verificadas duas posições: a casa do Pac-Man e a casa seguinte. Fantasmas assustados também são detetados.
- `visto`: direção do primeiro fantasma detetado, seguindo a ordem cima, baixo, esquerda, direita. Se nenhum for detetado, o valor é `Nenhum`.
- `livre(d)`: indica se a casa adjacente na direção `d` é transitável, isto é, se não tem parede e está dentro dos limites do mapa.
- `frente_livre`, `direita_livre`, `esquerda_livre` e `tras_livre`: indicam se a casa adjacente em cada direção relativa à orientação do Pac-Man é transitável.
- `atual`: direção em que o Pac-Man se está a mover.
- `atras`: direção oposta a `atual`.
- `bolinha_acima`, `bolinha_abaixo`, `bolinha_à_esquerda` e `bolinha_à_direita`: indicam se há uma bolinha ou uma Power Pellet na casa do Pac-Man ou na casa seguinte da respetiva direção. A verificação termina ao encontrar uma parede.


## 2. Ações

- `mover(d)`: avançar para a casa adjacente na direção `d` e passar a seguir nessa direção.
- `fugir`: avançar para a casa adjacente na direção oposta à do fantasma observado (`visto`) e passar a seguir nessa direção.
- `seguir_bolinha`: escolher a primeira direção livre, diferente de `visto`, cujo sensor detete uma bolinha; avançar uma casa nessa direção. Verificar as direções por esta prioridade: `atual`, cima, baixo, esquerda e direita.
- `mover_frente`: avançar uma casa na direção atual, mantendo essa direção.
- `mover_direita`: avançar para a casa adjacente à direita, relativamente à direção atual, e passar a seguir nessa direção.
- `mover_esquerda`: avançar para a casa adjacente à esquerda, relativamente à direção atual, e passar a seguir nessa direção.
- `mover_tras`: avançar para a casa adjacente atrás do Pac-Man e inverter a direção.


## 3. Sistema de produção

As regras são avaliadas por ordem; executa-se a primeira cuja condição seja verdadeira. Para simplificar a escrita, `sem_fuga` significa `visto = Nenhum ∨ ¬livre(oposta(visto))`, `frente_escolhida` significa `frente_livre ∧ atual ≠ visto`, e `bolinha_escolhivel` significa que existe uma direção `d` em `[atual, cima, baixo, esquerda, direita]` tal que `livre(d) ∧ d ≠ visto ∧ bolinha(d)`.

| Ordem | Condições | Ação |
|---:|---|---|
| 1 | `visto ≠ Nenhum ∧ livre(oposta(visto))` | `fugir` |
| 2 | `sem_fuga ∧ bolinha_escolhivel` | `seguir_bolinha` |
| 3 | `sem_fuga ∧ ¬bolinha_escolhivel ∧ frente_escolhida` | `mover_frente` |
| 4 | `sem_fuga ∧ ¬bolinha_escolhivel ∧ ¬frente_escolhida ∧ direita_livre` | `mover_direita` |
| 5 | `sem_fuga ∧ ¬bolinha_escolhivel ∧ ¬frente_escolhida ∧ ¬direita_livre ∧ esquerda_livre` | `mover_esquerda` |
| 6 | `sem_fuga ∧ ¬bolinha_escolhivel ∧ ¬frente_escolhida ∧ ¬direita_livre ∧ ¬esquerda_livre ∧ tras_livre` | `mover_tras` |


## Registo do Modelo 2
- **Limitações observadas:**
  - Só verifica fantasmas na mesma linha ou coluna, na casa atual e na casa seguinte, sem paredes pelo meio; não deteta um fantasma que esteja perto numa direção diagonal ou numa interseção.
  - Quando não escolhe uma direção com bolinha, segue em frente se essa direção estiver livre e não for a direção do fantasma observado; caso contrário, tenta virar à direita, à esquerda e, por fim, para trás. Como não tem memória, não sabe onde estão as restantes bolinhas fora do alcance da perceção.
- **Propriedade:** a ação do Pac-Man é determinística para o mesmo estado; a aleatoriedade dos fantasmas é controlada pelas seeds da avaliação. As perceções de fantasmas e bolinhas usam alcance 2, incluindo a casa atual e a casa seguinte na direção considerada, sem paredes pelo meio.
- **Condições da avaliação:** 100 partidas, mapa `originalClassic.txt`, seeds 1–100, políticas de fantasmas do TP1.
- **Resultados:** pontuação média de 158.06; desvio padrão de 72.061; 0/100 vitórias; win rate de 0,0%.


---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Modelo 3 — Sistema de produção

## 0. Descrição do Modelo

- Este modelo mantém a fuga de fantasmas e, nos cruzamentos ou quando encontra uma parede, escolhe a direção com maior proporção de comida por casas transitáveis visíveis. Num corredor sem saídas laterais, continua em frente.


## 1. Perceções

- `fantasma_acima`, `fantasma_abaixo`, `fantasma_à_esquerda` e `fantasma_à_direita`: indicam se há um fantasma vivo na respetiva direção, em linha reta e sem paredes pelo meio. O alcance é 100 posições, incluindo a casa atual; fantasmas assustados também são detetados.
- `visto`: direção do primeiro fantasma detetado, pela ordem cima, baixo, esquerda, direita; vale `Nenhum` se não for detetado nenhum.
- `livre(d)`: indica se a casa adjacente na direção `d` é transitável.
- `atual`: direção atual do Pac-Man.
- `atras`: direção oposta a `atual`.
- `bolinha(d)`: indica se há uma bolinha ou Power Pellet na linha de visão da direção `d`, até ao alcance 100 ou à primeira parede.
- `casas_visiveis(d)`: número de casas transitáveis a partir da casa adjacente na direção `d`, em linha reta até à primeira parede ou ao limite do alcance.
- `comida_visivel(d)`: número de bolinhas e Power Pellets nessas casas; cada item conta como uma unidade.
- `ratio(d)`: `comida_visivel(d) / casas_visiveis(d)`. Como `d` tem de ser uma direção livre, o denominador é maior que zero.


## 2. Ações

- `mover(d)`: avançar para a casa adjacente na direção `d` e passar a seguir nessa direção.
- `fugir`: avançar para a casa adjacente na direção oposta à do fantasma observado (`visto`) e passar a seguir nessa direção.
- `seguir_em_frente`: avançar para a casa adjacente na direção atual, mantendo essa direção.
- `escolher_maior_ratio`: entre as direções livres, escolher a que tiver maior `ratio(d)` e avançar uma casa nessa direção. Em caso de empate, usar a ordem frente, direita, esquerda, trás.


## 3. Sistema de produção

As regras são avaliadas por ordem; executa-se a primeira cuja condição seja verdadeira. `ponto_de_decisao` significa que a direção atual está bloqueada ou que existe uma saída livre à direita ou à esquerda.

| Ordem | Condições | Ação |
|---:|---|---|
| 1 | `visto ≠ Nenhum ∧ livre(oposta(visto))` | `fugir` |
| 2 | `(visto = Nenhum ∨ ¬livre(oposta(visto))) ∧ ponto_de_decisao` | `escolher_maior_ratio` |
| 3 | `(visto = Nenhum ∨ ¬livre(oposta(visto))) ∧ ¬ponto_de_decisao ∧ livre(atual)` | `seguir_em_frente` |


## Registo do Modelo 3

- **Condições da avaliação:** 100 partidas, mapa `originalClassic.txt`, seeds 1–100, políticas de fantasmas do TP1.
- **Resultados:** pontuação média de 201,95; desvio padrão de 79,922; 36/100 vitórias; win rate de 36,0%.


---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Modelo 4 — Sistema de produção

## 0. Descrição do Modelo

- Este modelo mantém a escolha de caminhos pela proporção de comida e casas transitáveis. Ao detetar um fantasma não assustado, segue na direção oposta; se essa rota ficar bloqueada, tenta contorná-la pela direita e depois pela esquerda.


## 1. Perceções

- `fantasma_perigoso(d)`: existe um fantasma vivo e não assustado na direção `d`, em linha reta e sem paredes pelo meio. O alcance é 3 posições, incluindo a casa atual e até duas casas seguintes.
- Fantasmas assustados não são considerados por `fantasma_perigoso(d)` e, por isso, não ativam a fuga.
- `visto`: direção do primeiro fantasma perigoso detetado, pela ordem cima, baixo, esquerda, direita; vale `Nenhum` se não for detetado nenhum.
- `livre(d)`: indica se a casa adjacente na direção `d` é transitável.
- `atual`: direção atual do Pac-Man.
- `atras`: direção oposta a `atual`.
- `bolinha(d)`: indica se há uma bolinha ou Power Pellet na linha de visão da direção `d`, até ao alcance 100 ou à primeira parede.
- `casas_visiveis(d)`: número de casas transitáveis a partir da casa adjacente na direção `d`, em linha reta até à primeira parede ou ao limite do alcance.
- `comida_visivel(d)`: número de bolinhas e Power Pellets nessas casas; cada item conta como uma unidade.
- `ratio(d)`: `comida_visivel(d) / casas_visiveis(d)`.


## 2. Ações

- `fugir`: avançar na direção oposta à do fantasma perigoso observado (`visto`).
- `contornar_direita`: quando a direção de fuga está bloqueada, avançar para a primeira casa à direita dessa direção, se estiver livre.
- `contornar_esquerda`: se a direção de fuga e a saída à direita estiverem bloqueadas, avançar para a primeira casa à esquerda da direção de fuga, se estiver livre.
- `mover_unica_saida`: avançar na única direção transitável que resta, quando a rota de fuga e as duas saídas laterais estão bloqueadas.
- `seguir_em_frente`: avançar para a casa adjacente na direção atual, mantendo essa direção.
- `escolher_maior_ratio`: entre as direções livres, escolher a de maior `ratio(d)` e avançar uma casa nessa direção. Em caso de empate, usar a ordem frente, direita, esquerda, trás.


## 3. Sistema de produção

As regras são avaliadas por ordem; executa-se a primeira cuja condição seja verdadeira. `direita(d)` e `esquerda(d)` indicam as direções imediatamente à direita e à esquerda de `d`, respetivamente. `ponto_de_decisao` significa que a direção atual está bloqueada ou que existe uma saída livre à direita ou à esquerda.

| Ordem | Condições | Ação |
|---:|---|---|
| 1 | `visto ≠ Nenhum ∧ livre(oposta(visto))` | `fugir` |
| 2 | `visto ≠ Nenhum ∧ ¬livre(oposta(visto)) ∧ livre(direita(oposta(visto)))` | `contornar_direita` |
| 3 | `visto ≠ Nenhum ∧ ¬livre(oposta(visto)) ∧ ¬livre(direita(oposta(visto))) ∧ livre(esquerda(oposta(visto)))` | `contornar_esquerda` |
| 4 | `visto ≠ Nenhum ∧ ¬livre(oposta(visto)) ∧ ¬livre(direita(oposta(visto))) ∧ ¬livre(esquerda(oposta(visto))) ∧ livre(visto)` | `mover_unica_saida` |
| 5 | `visto = Nenhum ∧ ponto_de_decisao` | `escolher_maior_ratio` |
| 6 | `visto = Nenhum ∧ ¬ponto_de_decisao ∧ livre(atual)` | `seguir_em_frente` |


## Registo do Modelo 4

- **Condições da avaliação:** 100 partidas, mapa `originalClassic.txt`, seeds 1–100, políticas de fantasmas do TP1. Perceção de fantasmas perigosos com alcance 3, incluindo a casa atual e até duas casas seguintes em linha reta, sem paredes pelo meio.
- **Resultados:** pontuação média de 96,86; desvio padrão de 31,053; 0/100 vitórias; win rate de 0,0%.


---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Modelo 5 — Sistema de produção

## 0. Descrição do Modelo

- Este modelo copia o Modelo 4. A única alteração ocorre durante a fuga de um fantasma não assustado: se a direção oposta ao fantasma estiver bloqueada, tenta contornar pela esquerda antes de tentar pela direita. Nos restantes casos, mantém as regras do Modelo 4.


## 1. Perceções

- Usa as mesmas perceções do Modelo 4: `fantasma_perigoso(d)` deteta fantasmas vivos não assustados em linha reta, até 3 posições incluindo a casa atual, e termina numa parede.
- `visto`, `livre(d)`, `atual`, `atras`, `bolinha(d)`, `casas_visiveis(d)`, `comida_visivel(d)` e `ratio(d)` têm as mesmas definições do Modelo 4.


## 2. Ações

- Usa as mesmas ações do Modelo 4. Durante a fuga, `contornar_esquerda` é tentada antes de `contornar_direita` quando a direção oposta ao fantasma está bloqueada.


## 3. Sistema de produção

As regras são avaliadas por ordem; executa-se a primeira cuja condição seja verdadeira. `direita(d)` e `esquerda(d)` indicam as direções imediatamente à direita e à esquerda de `d`, respetivamente.

| Ordem | Condições | Ação |
|---:|---|---|
| 1 | `visto ≠ Nenhum ∧ livre(oposta(visto))` | `fugir` |
| 2 | `visto ≠ Nenhum ∧ ¬livre(oposta(visto)) ∧ livre(esquerda(oposta(visto)))` | `contornar_esquerda` |
| 3 | `visto ≠ Nenhum ∧ ¬livre(oposta(visto)) ∧ ¬livre(esquerda(oposta(visto))) ∧ livre(direita(oposta(visto)))` | `contornar_direita` |
| 4 | `visto ≠ Nenhum ∧ ¬livre(oposta(visto)) ∧ ¬livre(esquerda(oposta(visto))) ∧ ¬livre(direita(oposta(visto))) ∧ livre(visto)` | `mover_unica_saida` |
| 5 | `visto = Nenhum ∧ ponto_de_decisao` | `escolher_maior_ratio` |
| 6 | `visto = Nenhum ∧ ¬ponto_de_decisao ∧ livre(atual)` | `seguir_em_frente` |


## Registo do Modelo 5

- **Condições da avaliação:** 100 partidas, mapa `originalClassic.txt`, seeds 1–100, políticas de fantasmas do TP1. Perceção de fantasmas perigosos com alcance 3, incluindo a casa atual e até duas casas seguintes em linha reta, sem paredes pelo meio.
- **Resultados:** pontuação média de 155,19; desvio padrão de 83,081; 1/100 vitórias; win rate de 1,0%.


---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Modelo 10 — Sistema de produção

## 0. Descrição do Modelo

- Esta branch acrescenta o Modelo 10 como a única nova implementação; não inclui implementações autónomas dos Modelos 8 e 9. Mantém como base os modelos que já existiam em `teste`.
- O modelo foge de fantasmas perigosos, escolhe direções com base na comida visível e evita subir enquanto outra saída válida mostrar comida.
- Após 30 movimentos sem comer, só ativa a exploração se não houver comida visível em nenhuma direção.
- Uma vez ativada, mantém o foco no quadrante superior direito até lá chegar. A fuga de fantasmas pode interromper temporariamente o percurso.


## 1. Perceções

- Posição e direção atuais do Pac-Man, saídas válidas e paredes adjacentes.
- Fantasmas perigosos visíveis em linha reta até alcance 3; fantasmas assustados não contam como perigo.
- Comida e casas livres visíveis em linha reta até alcance 100, sem atravessar paredes.
- Posição atual e dimensões do tabuleiro, para calcular o quadrante superior direito; não consulta o mapa completo.
- Contador interno de movimentos sem comer e estado ativo/inativo da exploração.


## 2. Ações

- Fugir para o lado oposto ao fantasma; se estiver bloqueado, contornar pela esquerda primeiro e inverter só se for a única saída.
- Seguir em frente em corredores sem saídas laterais.
- Nos cruzamentos, escolher a saída válida com maior ratio de comida visível por casas visíveis, usando a ordem frente, direita, esquerda, trás. Se outra saída válida que não aponta para cima mostrar comida, não considerar a saída para cima.
- Na exploração, escolher uma saída local que aproxime do quadrante superior direito; evitar inverter imediatamente quando houver outra saída.


## 3. Sistema de produção

| Ordem | Condições | Ação |
|---:|---|---|
| 1–4 | Fantasma perigoso visível até alcance 3 | Fugir; se necessário, contornar pela esquerda, depois pela direita, e inverter apenas se for a única saída |
| 5 | 30 movimentos sem comer e não existe comida visível | Ativar o foco no quadrante superior direito |
| 6 | Exploração ativa e quadrante superior direito ainda não alcançado | Aproximar-se do destino pelas saídas locais |
| 7 | Quadrante superior direito alcançado | Terminar exploração, reiniciar o contador e aplicar as regras normais |
| 8 | 30 movimentos sem comer e ainda existe comida visível | Continuar com as regras normais |
| 9 | Sem exploração ativa e corredor sem saídas laterais | Seguir em frente |
| 10 | Decisão por ratio e existe saída não superior com comida visível | Escolher pelo ratio entre essas saídas |
| 11 | Decisão por ratio sem comida visível nas saídas não superiores | Escolher pelo ratio entre todas as saídas válidas |


## Registo do Modelo 10

- **Memória:** contador saturado de movimentos sem bolinha; o destino é fixo, superior direito (cinco bits no total).
- **Condições da avaliação:** por avaliar.
- **Resultados:** por avaliar.
