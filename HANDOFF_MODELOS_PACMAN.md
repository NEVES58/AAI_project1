# Contexto de passagem — AAI Project 1

Este ficheiro resume o estado do projeto e as decisões tomadas para permitir continuar o trabalho noutra conversa ou computador.

## Repositório e branch

- Repositório: `NEVES58/AAI_project1`.
- Branch de trabalho: `feature/model-4-frightened-ghost-routing`.
- Base atual: `origin/main` no commit `2db4d07`.
- A branch inclui as alterações de código e documentação descritas abaixo, além da alteração local já existente em `game_engine.py` que ativa `VISUALISE = True`.

## Estrutura relevante

- `agents.py`: agentes reativos Pac-Man e seletor global `Modelo`.
- `pacman_perceptions.py`: sensores direcionais para fantasmas, fantasmas assustados e bolinhas; inclui também as novas contagens para os Modelos 3 e 4.
- `game_engine.py`: motor do jogo, mapa, movimento, colisões e execução.
- `pacman.py`: execução de avaliações repetidas, atualmente com 100 partidas.
- `sistema_producao.md`: descrições, perceções, ações, regras e registos dos modelos.
- `maps/originalClassic.txt`: mapa usado nas avaliações documentadas.

## Modelos documentados e implementados

- **Modelo 0:** movimento relativo à orientação do Pac-Man, com prioridade frente, direita, esquerda e trás. Verifica apenas casas transitáveis.
- **Modelo 1:** foge de um fantasma detetado até alcance 4; se não puder fugir, segue em frente quando seguro e usa a prioridade de viragem do Modelo 0.
- **Modelo 2:** mantém a fuga de fantasmas, procura bolinhas até alcance 2 e depois usa o movimento base do Modelo 0.
- **Modelo 3:** usa alcance 100 em linha reta, parando nas paredes. Em cruzamentos ou quando a frente está bloqueada, escolhe a direção livre com maior razão `comida / casas transitáveis`; cada bolinha e Power Pellet conta como uma unidade. Empates: frente, direita, esquerda, trás.
- **Modelo 4:** extensão do Modelo 3, atualmente selecionada por `Modelo = 4`. Só foge de fantasmas vivos não assustados. Segue na direção oposta ao fantasma; se essa rota estiver bloqueada, tenta virar à direita e depois à esquerda relativamente à rota de fuga. Só volta na direção do fantasma se essa for a única saída transitável. Sem fantasma perigoso visível, mantém a decisão por ratio do Modelo 3.

## Decisões e limitações conhecidas

- Os sensores direcionais veem em linha reta e terminam numa parede; alcance 100 não permite ver por trás de esquinas.
- O Modelo 4 é reativo e não guarda um estado persistente de fuga. Se deixar de detetar o fantasma, retoma a escolha por ratio.
- `dangerous_ghost_in_direction(...)` filtra fantasmas assustados diretamente no estado do jogo, para continuar a detetar fantasmas não assustados mesmo quando há um assustado no mesmo corredor.
- O contador `visible_cells_and_food(...)` conta casas transitáveis a partir da casa imediatamente seguinte e termina numa parede, num limite do mapa ou no alcance.
- A documentação mantém os resultados já registados dos Modelos 0–2; os resultados dos Modelos 3 e 4 ainda estão por avaliar.
- A configuração local `VISUALISE = True` em `game_engine.py` foi preservada nesta branch. Pode tornar as avaliações mais lentas.

## Verificação e próximos passos

- `git diff --check` passou nas alterações atuais.
- Não foram executadas simulações nem testes automatizados para os Modelos 3 e 4.
- Próximo passo recomendado: rever o diff e executar uma avaliação do Modelo 4 antes de atualizar os resultados do relatório.
- Depois de publicar esta branch, abrir um PR para `main` e registar o link abaixo.

## Pull request

- Estado/link: a criar.
