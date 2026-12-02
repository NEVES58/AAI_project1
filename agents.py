import game_engine
import pygame
import pacman_perceptions
import random
import numpy as np

def keyboard_controller(game_state):
    direction = None
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_state['running'] = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction = 'up'
            elif event.key == pygame.K_DOWN:
                direction = 'down'
            elif event.key == pygame.K_LEFT:
                direction = 'left'
            elif event.key == pygame.K_RIGHT:
                direction = 'right'
                
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    
    if (direction is None and not game_engine.PACMAN_CONTINUOUS_MOTION) or direction in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        pacman['previous_direction'] = pacman['direction']
        pacman['direction'] = direction
            
    elif direction is not None and direction not in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        #pacman['previous_direction'] = pacman['direction']
        pacman['next_direction'] = direction
        
    elif direction is None and game_engine.PACMAN_CONTINUOUS_MOTION and pacman['next_direction'] in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        pacman['previous_direction'] = pacman['direction']

        pacman['direction'] = pacman['next_direction']
        pacman['next_direction'] = None
        
def random_walk(agent, game_state):
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    directions = game_engine.get_valid_directions((agent['x'],agent['y']), grid, grid_size)
    if len(directions)>1 and agent['direction'] is not None and game_engine.opposite_direction(agent['direction']) in directions:
        directions.remove(game_engine.opposite_direction(agent['direction']))

    agent['direction'] = random.choice(directions)
    

def stationary_agent(ghost, game_state):
    pass
    
#ACTIONS
def up(game_state):
    game_engine.set_pacman_direction(game_state,'up')
    
def down(game_state):
    game_engine.set_pacman_direction(game_state,'down')
    
def left(game_state):
    game_engine.set_pacman_direction(game_state,'left')
    
def right(game_state):
    game_engine.set_pacman_direction(game_state,'right')
    
##---TP1---    
Modelo = 2
def pacman_reactive_agent(game_state):
    if Modelo == 0:
        PacMan_modelo_0(game_state)
    elif Modelo == 1:
        PacMan_modelo_1(game_state)
    elif Modelo == 2:
        PacMan_modelo_2(game_state)

   
    
def PacMan_modelo_0(game_state):
    """Model 0: go forward; if blocked, prefer right, then left, then back."""
    pacman = game_state['pacman']
    position = (pacman['x'], pacman['y'])
    heading = pacman['direction']

    # Perceptions and actions are relative to Pac-Man's current heading, while
    # the game engine represents directions as absolute grid directions.
    right_turn = {
        'up': 'right',
        'right': 'down',
        'down': 'left',
        'left': 'up',
    }
    left_turn = {
        'up': 'left',
        'left': 'down',
        'down': 'right',
        'right': 'up',
    }
    relative_directions = {
        'front': heading,
        'right': right_turn[heading],
        'left': left_turn[heading],
        'back': game_engine.opposite_direction(heading),
    }

    valid_directions = game_engine.get_valid_directions(
        position, game_state['grid'], game_state['grid_size']
    )

    # Production rules, in priority order: front, right, left, back.
    for relative_direction in ('front', 'right', 'left', 'back'):
        direction = relative_directions[relative_direction]
        if direction in valid_directions:
            game_engine.set_pacman_direction(game_state, direction)
            return    

def PacMan_modelo_1(game_state):
    """Modelo 1: fugir do fantasma se estiver perto; senão, seguir em frente e virar nas paredes."""
    pacman = game_state['pacman']
    position = (pacman['x'], pacman['y'])
    valid = game_engine.get_valid_directions(position, game_state['grid'], game_state['grid_size'])
    atual = pacman['direction']
    atras = game_engine.opposite_direction(atual)

    # Fantasma perigoso visto
    visto = None
    if pacman_perceptions.ghost_up(game_state, 4):
        visto = 'up'
    elif pacman_perceptions.ghost_down(game_state, 4):
        visto = 'down'
    elif pacman_perceptions.ghost_left(game_state, 4):
        visto = 'left'
    elif pacman_perceptions.ghost_right(game_state, 4):
        visto = 'right'

    # Regra 1: fantasma a menos de 4 celulas  ir para a direção oposta
    if visto is not None and game_engine.opposite_direction(visto) in valid:
        game_engine.set_pacman_direction(game_state, game_engine.opposite_direction(visto))
    # Regra 2: seguir em frente
    elif atual in valid and atual != visto:
        game_engine.set_pacman_direction(game_state, atual)
    # Regra 3: virar para o lado se encontrar parede
    else:
        escolha = valid[0]
        for d in valid:
            if d != atras:
                escolha = d
                break
        game_engine.set_pacman_direction(game_state, escolha)

def PacMan_modelo_2(game_state):
    """Modelo 2: fugir de um fantasma que esteja perto; ir para bolinhas que estejam perto; 
    senão, seguir em frente e virar nas paredes."""
    pacman = game_state['pacman']
    position = (pacman['x'], pacman['y'])
    valid = game_engine.get_valid_directions(position, game_state['grid'], game_state['grid_size'])
    atual = pacman['direction']
    atras = game_engine.opposite_direction(atual)

    # Fantasma perto
    visto = None
    if pacman_perceptions.ghost_up(game_state, 2):
        visto = 'up'
    elif pacman_perceptions.ghost_down(game_state, 2):
        visto = 'down'
    elif pacman_perceptions.ghost_left(game_state, 2):
        visto = 'left'
    elif pacman_perceptions.ghost_right(game_state, 2):
        visto = 'right'

    # Bolinha à vista em cada direção
    bolinha = {'up': pacman_perceptions.dot_up(game_state, 2),
               'down': pacman_perceptions.dot_down(game_state, 2),
               'left': pacman_perceptions.dot_left(game_state, 2),
               'right': pacman_perceptions.dot_right(game_state, 2)}

    # Regra 1: fantasma à vista -> ir para a direção oposta
    if visto is not None and game_engine.opposite_direction(visto) in valid:
        game_engine.set_pacman_direction(game_state, game_engine.opposite_direction(visto))
        return

    # Regra 2: bolinha adjacente -> ir lá 
    for d in [atual, 'up', 'down', 'left', 'right']:
        if d in valid and d != visto and bolinha[d]:
            game_engine.set_pacman_direction(game_state, d)
            return

    # Regra 3: seguir em frente
    if atual in valid and atual != visto:
        game_engine.set_pacman_direction(game_state, atual)
        return

    # Regra 4: virar para o lado 
    escolha = valid[0]
    for d in valid:
        if d != atras:
            escolha = d
            break
    game_engine.set_pacman_direction(game_state, escolha)


def blinky_agent(ghost, game_state):
    #moves towards pacman
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']


    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
    
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, (pacman['x'],pacman['y']))
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, (pacman['x'],pacman['y']))
        
        if cand_dist < best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir
    
    
def pinky_agent(ghost, game_state):
    #moves to 4 cells in front of pacman
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']

    target_pos = game_engine.compute_new_pos((pacman['x'],pacman['y']), pacman['direction'], 4)

    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
    
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, target_pos)
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, target_pos)
        
        if cand_dist < best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir

    
def inky_agent(ghost, game_state):
    random_walk(ghost, game_state)
    
def clyde_agent(ghost, game_state):
    #moves towards pacman if far, otherwise moves randomly
    pacman = game_state['pacman']
    dist = game_engine.manhattan_distance((ghost['x'],ghost['y']), (pacman['x'],pacman['y']))
    if dist > 5:
        blinky_agent(ghost, game_state)
    else:
        random_walk(ghost, game_state)
    


def run_away_from_pacman(ghost, game_state):
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']


    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
        
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, (pacman['x'],pacman['y']))
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, (pacman['x'],pacman['y']))
        
        if cand_dist > best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir
    
    


def get_neighbours(s, valid_positions):
    valid_neighbours = []
    xs, ys = valid_positions[s]
    for x in (xs-1, xs, xs+1):
        for y in (ys-1, ys, ys+1):
            if (x, y) in valid_positions:
                valid_neighbours.append(valid_positions.index((x,y)))
    return valid_neighbours
            

    
    
