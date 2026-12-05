import game_engine
import pygame
import pacman_perceptions
import random
import numpy as np
import heapq
from collections import deque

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
Modelo = 10
def pacman_reactive_agent(game_state):
    if Modelo == 0:
        PacMan_modelo_0(game_state)
    elif Modelo == 1:
        PacMan_modelo_1(game_state)
    elif Modelo == 2:
        PacMan_modelo_2(game_state)
    elif Modelo == 3:
        PacMan_modelo_3(game_state)
    elif Modelo == 4:
        PacMan_modelo_4(game_state)
    elif Modelo == 5:
        PacMan_modelo_5(game_state)
    elif Modelo == 6:
        PacMan_modelo_6(game_state)
    elif Modelo == 7:
        PacMan_modelo_7(game_state)
    elif Modelo == 10:
        PacMan_modelo_10(game_state)

   
    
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


def _choose_model_0_turn(valid_directions, heading):
    """Use Model 0's relative turn priority after forward movement is ruled out."""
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
    turn_order = (
        right_turn[heading],
        left_turn[heading],
        game_engine.opposite_direction(heading),
    )
    for direction in turn_order:
        if direction in valid_directions:
            return direction
    return None

def PacMan_modelo_1(game_state):
    """Modelo 1: fugir do fantasma se estiver perto; senão, seguir em frente e virar nas paredes."""
    pacman = game_state['pacman']
    position = (pacman['x'], pacman['y'])
    valid = game_engine.get_valid_directions(position, game_state['grid'], game_state['grid_size'])
    atual = pacman['direction']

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
    else:
        escolha = _choose_model_0_turn(valid, atual)
        if escolha is not None:
            game_engine.set_pacman_direction(game_state, escolha)

def PacMan_modelo_2(game_state):
    """Modelo 2: fugir de um fantasma que esteja perto; ir para bolinhas que estejam perto; 
    senão, seguir em frente e virar nas paredes."""
    pacman = game_state['pacman']
    position = (pacman['x'], pacman['y'])
    valid = game_engine.get_valid_directions(position, game_state['grid'], game_state['grid_size'])
    atual = pacman['direction']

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

    # Apply Model 0's right, left, back turn priority after the earlier rules.
    escolha = _choose_model_0_turn(valid, atual)
    if escolha is not None:
        game_engine.set_pacman_direction(game_state, escolha)


def PacMan_modelo_3(game_state):
    """Flee from visible ghosts, then choose branches by food density."""
    pacman = game_state['pacman']
    position = (pacman['x'], pacman['y'])
    valid = game_engine.get_valid_directions(
        position, game_state['grid'], game_state['grid_size']
    )
    atual = pacman['direction']

    # Keep Model 2's ghost perception and priority, with the new range.
    visto = None
    if pacman_perceptions.ghost_up(game_state, 100):
        visto = 'up'
    elif pacman_perceptions.ghost_down(game_state, 100):
        visto = 'down'
    elif pacman_perceptions.ghost_left(game_state, 100):
        visto = 'left'
    elif pacman_perceptions.ghost_right(game_state, 100):
        visto = 'right'

    if visto is not None:
        escape = game_engine.opposite_direction(visto)
        if escape in valid:
            game_engine.set_pacman_direction(game_state, escape)
            return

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
        'front': atual,
        'right': right_turn[atual],
        'left': left_turn[atual],
        'back': game_engine.opposite_direction(atual),
    }

    # In a straight corridor, keep moving. Re-evaluate at branches or walls.
    has_side_exit = (
        relative_directions['right'] in valid
        or relative_directions['left'] in valid
    )
    if atual in valid and not has_side_exit:
        game_engine.set_pacman_direction(game_state, atual)
        return

    # Compare every available exit, breaking ties front, right, left, back.
    candidates = [
        relative_directions[relative]
        for relative in ('front', 'right', 'left', 'back')
        if relative_directions[relative] in valid
    ]
    if not candidates:
        return

    best_direction = candidates[0]
    best_cells, best_food = pacman_perceptions.visible_cells_and_food(
        game_state, best_direction, 100
    )
    for direction in candidates[1:]:
        cells, food = pacman_perceptions.visible_cells_and_food(
            game_state, direction, 100
        )
        # Compare ratios exactly; equal ratios retain the earlier direction.
        if food * best_cells > best_food * cells:
            best_direction = direction
            best_cells, best_food = cells, food

    game_engine.set_pacman_direction(game_state, best_direction)


def PacMan_modelo_6(game_state):
    """Use Model 3's food ratios, fleeing normal ghosts and pursuing scared ones."""
    pacman = game_state['pacman']
    position = (pacman['x'], pacman['y'])
    valid = game_engine.get_valid_directions(
        position, game_state['grid'], game_state['grid_size']
    )
    atual = pacman['direction']

    # Keep Model 3's directional priority, but separate dangerous and scared ghosts.
    normal_ghost = None
    for direction in ('up', 'down', 'left', 'right'):
        if pacman_perceptions.dangerous_ghost_in_direction(
            game_state, direction, 100
        ):
            normal_ghost = direction
            break

    if normal_ghost is not None:
        escape = game_engine.opposite_direction(normal_ghost)
        if escape in valid:
            game_engine.set_pacman_direction(game_state, escape)
            return
    else:
        scared_ghost = None
        for direction in ('up', 'down', 'left', 'right'):
            if pacman_perceptions.frightened_ghost_in_direction(
                game_state, direction, 100
            ):
                scared_ghost = direction
                break

        if scared_ghost in valid:
            game_engine.set_pacman_direction(game_state, scared_ghost)
            return

    # Keep Model 3's corridor and food-density behavior as the fallback.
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
        'front': atual,
        'right': right_turn[atual],
        'left': left_turn[atual],
        'back': game_engine.opposite_direction(atual),
    }
    has_side_exit = (
        relative_directions['right'] in valid
        or relative_directions['left'] in valid
    )
    if atual in valid and not has_side_exit:
        game_engine.set_pacman_direction(game_state, atual)
        return

    candidates = [
        relative_directions[relative]
        for relative in ('front', 'right', 'left', 'back')
        if relative_directions[relative] in valid
    ]
    if not candidates:
        return

    best_direction = candidates[0]
    best_cells, best_food = pacman_perceptions.visible_cells_and_food(
        game_state, best_direction, 100
    )
    for direction in candidates[1:]:
        cells, food = pacman_perceptions.visible_cells_and_food(
            game_state, direction, 100
        )
        if food * best_cells > best_food * cells:
            best_direction = direction
            best_cells, best_food = cells, food

    game_engine.set_pacman_direction(game_state, best_direction)


def _model7_distance_map(sources, grid, grid_size):
    """Return maze distances from one or more positions to every reachable cell."""
    distances = {}
    queue = deque()
    for source in sources:
        if source not in distances:
            distances[source] = 0
            queue.append(source)

    while queue:
        position = queue.popleft()
        x, y = position
        for direction in game_engine.get_valid_directions(
            position, grid, grid_size
        ):
            neighbor = game_engine.compute_new_pos(position, direction)
            if neighbor not in distances:
                distances[neighbor] = distances[position] + 1
                queue.append(neighbor)
    return distances


def _model7_neighbors(position, grid, grid_size):
    for direction in game_engine.get_valid_directions(
        position, grid, grid_size
    ):
        yield game_engine.compute_new_pos(position, direction)


def _model7_cell_cost(position, grid, grid_size, ghost_distances):
    """Charge more for cells close to a normal ghost or at a risky dead end."""
    ghost_distance = ghost_distances.get(position, float('inf'))
    if ghost_distance == 0:
        risk = 80
    elif ghost_distance == 1:
        risk = 24
    elif ghost_distance == 2:
        risk = 9
    elif ghost_distance == 3:
        risk = 3
    else:
        risk = 0

    if len(list(_model7_neighbors(position, grid, grid_size))) <= 1 and ghost_distance <= 5:
        risk += 6
    return 1 + risk


def _model7_path_costs(start, grid, grid_size, ghost_distances):
    """Dijkstra costs from a candidate first step, weighted by ghost danger."""
    costs = {start: _model7_cell_cost(start, grid, grid_size, ghost_distances)}
    queue = [(costs[start], start)]

    while queue:
        cost, position = heapq.heappop(queue)
        if cost != costs[position]:
            continue
        for neighbor in _model7_neighbors(position, grid, grid_size):
            new_cost = cost + _model7_cell_cost(
                neighbor, grid, grid_size, ghost_distances
            )
            if new_cost < costs.get(neighbor, float('inf')):
                costs[neighbor] = new_cost
                heapq.heappush(queue, (new_cost, neighbor))
    return costs


def PacMan_modelo_7(game_state):
    """Plan toward useful targets while accounting for maze distance and ghost risk."""
    pacman = game_state['pacman']
    position = (pacman['x'], pacman['y'])
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    valid = game_engine.get_valid_directions(position, grid, grid_size)
    heading = pacman['direction']

    normal_ghosts = [
        (ghost['x'], ghost['y']) for ghost in game_state['ghosts']
        if ghost['alive'] and not ghost['scared']
    ]
    frightened_ghosts = [
        (ghost['x'], ghost['y']) for ghost in game_state['ghosts']
        if ghost['alive'] and ghost['scared']
    ]
    ghost_distances = _model7_distance_map(normal_ghosts, grid, grid_size)
    scared_distances = _model7_distance_map([position], grid, grid_size)
    nearest_normal = ghost_distances.get(position, float('inf'))

    # Give a useful bonus to power pellets when a normal ghost is approaching.
    targets = []
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            target = (x, y)
            if cell == game_engine.DOT:
                targets.append((target, 0))
            elif cell == game_engine.POWER_PELLET:
                power_bonus = 15 if nearest_normal <= 8 else 0
                targets.append((target, power_bonus))

    # Chase frightened ghosts only when they are close and no normal ghost is near.
    if nearest_normal > 8:
        for ghost_position in frightened_ghosts:
            distance = scared_distances.get(ghost_position, float('inf'))
            if distance == 0 or distance > 3:
                continue
            targets.append((ghost_position, 10))

    if not valid:
        return

    turn_right = {
        'up': 'right', 'right': 'down', 'down': 'left', 'left': 'up',
    }
    turn_left = {
        'up': 'left', 'left': 'down', 'down': 'right', 'right': 'up',
    }
    relative_order = (
        ('front', heading),
        ('right', turn_right[heading]),
        ('left', turn_left[heading]),
        ('back', game_engine.opposite_direction(heading)),
    )
    ordered_candidates = [
        (name, direction)
        for name, direction in relative_order
        if direction in valid
    ]

    best_direction = ordered_candidates[0][1]
    best_score = float('inf')
    for _, direction in ordered_candidates:
        first_step = game_engine.compute_new_pos(position, direction)
        path_costs = _model7_path_costs(
            first_step, grid, grid_size, ghost_distances
        )
        candidate_score = min(
            (path_costs[target] - bonus
             for target, bonus in targets if target in path_costs),
            default=float('inf'),
        )
        if candidate_score < best_score:
            best_score = candidate_score
            best_direction = direction

    # If there are no remaining pellets or reachable targets, prefer the safest exit.
    if best_score == float('inf'):
        safest = min(
            ordered_candidates,
            key=lambda item: (
                ghost_distances.get(
                    game_engine.compute_new_pos(position, item[1]), float('inf')
                ),
                -len(list(_model7_neighbors(
                    game_engine.compute_new_pos(position, item[1]), grid, grid_size
                ))),
                ordered_candidates.index(item),
            ),
        )
        best_direction = safest[1]

    game_engine.set_pacman_direction(game_state, best_direction)


def PacMan_modelo_4(game_state):
    """Use Model 3's ratios and Model 4's right-first ghost avoidance."""
    _pacman_modelo_4_variant(game_state, prefer_left_when_fleeing=False)


def PacMan_modelo_5(game_state):
    """Copy Model 4, preferring left over right while fleeing ghosts."""
    _pacman_modelo_4_variant(game_state, prefer_left_when_fleeing=True)


def PacMan_modelo_10(game_state):
    """Use Model 9, with deterministic corner exploration after inactivity."""
    stagnation_limit = 30
    _pacman_modelo_4_variant(
        game_state,
        prefer_left_when_fleeing=True,
        defer_up_until_nonup_food_cleared=True,
        stagnation_corner_escape=True,
        stagnation_limit=stagnation_limit,
    )


def _pacman_modelo_4_variant(
    game_state,
    prefer_left_when_fleeing,
    defer_up_until_nonup_food_cleared=False,
    stagnation_corner_escape=False,
    stagnation_limit=None,
):
    pacman = game_state['pacman']
    position = (pacman['x'], pacman['y'])
    valid = game_engine.get_valid_directions(
        position, game_state['grid'], game_state['grid_size']
    )
    atual = pacman['direction']

    memory = None
    if stagnation_corner_escape:
        memory = pacman.setdefault(
            '_model10_memory',
            {
                'moves_without_food': 0,
            },
        )

    def set_direction(direction):
        game_engine.set_pacman_direction(game_state, direction)
        if memory is not None:
            if memory['moves_without_food'] > stagnation_limit:
                return
            next_position = game_engine.compute_new_pos(position, direction)
            next_x, next_y = next_position
            next_cell = game_state['grid'][next_y][next_x]
            if next_cell in (
                game_engine.DOT,
                game_engine.POWER_PELLET,
            ):
                memory['moves_without_food'] = 0
            else:
                memory['moves_without_food'] = min(
                    stagnation_limit,
                    memory['moves_without_food'] + 1,
                )

    # Find the first visible non-frightened ghost in the established order.
    visto = None
    for direction in ('up', 'down', 'left', 'right'):
        if pacman_perceptions.dangerous_ghost_in_direction(
            game_state, direction, 3
        ):
            visto = direction
            break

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
        'front': atual,
        'right': right_turn[atual],
        'left': left_turn[atual],
        'back': game_engine.opposite_direction(atual),
    }

    # Keep moving away from the ghost until the escape direction is blocked.
    if visto is not None:
        escape = game_engine.opposite_direction(visto)
        if escape in valid:
            set_direction(escape)
            return

        # At a wall, try the configured side relative to the escape route first.
        right_of_escape = right_turn[escape]
        left_of_escape = left_turn[escape]
        side_order = (
            (left_of_escape, right_of_escape)
            if prefer_left_when_fleeing
            else (right_of_escape, left_of_escape)
        )
        for direction in side_order:
            if direction in valid:
                set_direction(direction)
                return

        # Reverse toward the ghost only when it is the sole available exit.
        if visto in valid:
            set_direction(visto)
            return

    # Once the limit is reached, wait until no food is visible, then keep
    # steering toward the upper-right quadrant. Ghost escape remains first.
    if memory is not None and memory['moves_without_food'] == stagnation_limit:
        food_visible = any(
            pacman_perceptions.visible_cells_and_food(
                game_state, direction, 100
            )[1] > 0
            for direction in ('up', 'down', 'left', 'right')
        )
        if not food_visible:
            memory['moves_without_food'] = stagnation_limit + 1

    if (
        memory is not None
        and memory['moves_without_food'] == stagnation_limit + 1
    ):
        width, height = game_state['grid_size']
        middle_x, middle_y = width // 2, height // 2

        def distance_to_upper_right(x, y):
            dx = max(0, middle_x - x)
            dy = max(0, y - (middle_y - 1))
            return dx + dy

        if distance_to_upper_right(position[0], position[1]) == 0:
            memory['moves_without_food'] = 0
        else:
            preferred = ('right', 'up', 'down', 'left')
            non_reverse = [
                direction for direction in valid
                if direction != game_engine.opposite_direction(atual)
            ]
            corner_candidates = non_reverse if non_reverse else valid
            best_direction = min(
                corner_candidates,
                key=lambda direction: (
                    distance_to_upper_right(
                        *game_engine.compute_new_pos(position, direction)
                    ),
                    preferred.index(direction),
                ),
            )
            set_direction(best_direction)
            return

    # Without a turn choice, preserve Model 3's corridor and ratio behavior.
    has_side_exit = (
        relative_directions['right'] in valid
        or relative_directions['left'] in valid
    )
    if atual in valid and not has_side_exit:
        set_direction(atual)
        return

    candidates = [
        relative_directions[relative]
        for relative in ('front', 'right', 'left', 'back')
        if relative_directions[relative] in valid
    ]
    if defer_up_until_nonup_food_cleared:
        non_up_candidates_with_food = []
        for direction in candidates:
            if direction == 'up':
                continue
            _, food = pacman_perceptions.visible_cells_and_food(
                game_state, direction, 100
            )
            if food > 0:
                non_up_candidates_with_food.append(direction)
        if non_up_candidates_with_food:
            candidates = non_up_candidates_with_food

    if not candidates:
        return

    best_direction = candidates[0]
    best_cells, best_food = pacman_perceptions.visible_cells_and_food(
        game_state, best_direction, 100
    )
    for direction in candidates[1:]:
        cells, food = pacman_perceptions.visible_cells_and_food(
            game_state, direction, 100
        )
        if food * best_cells > best_food * cells:
            best_direction = direction
            best_cells, best_food = cells, food

    set_direction(best_direction)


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
            

    
    
