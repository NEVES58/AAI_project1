import game_engine
import agents
import numpy as np
import random
from contextlib import redirect_stdout
from io import StringIO

if __name__ == "__main__":
    #ghost order: 'Blinky', 'Pinky', 'Inky', 'Clyde'

    #---Test---
    '''
    pacman_policy = agents.keyboard_controller #use the arrow keys to control pacman
    ghost_policies = [agents.random_walk for _ in range(4)] 
    frightened_ghost_policies = [agents.random_walk for _ in range(4)]
    game_engine.main(pacman_policy, ghost_policies, frightened_ghost_policies, map_file='maps/originalClassic.txt')
    '''
    #---TP1---
    scores = np.zeros(100)
    wins = 0
    for i in range(100):
        random.seed(i+1)
        pacman_policy = agents.pacman_reactive_agent    
        ghost_policies = [agents.blinky_agent, agents.pinky_agent, agents.inky_agent, agents.clyde_agent] 
        frightened_ghost_policies = [agents.run_away_from_pacman for _ in range(4)]
        result_output = StringIO()
        with redirect_stdout(result_output):
            scores[i] = game_engine.main(pacman_policy, ghost_policies, frightened_ghost_policies, map_file='maps/originalClassic.txt')
        if "You won!" in result_output.getvalue():
            wins += 1
    print(f"Average score:  {np.mean(scores)} \nStandard deviation: {np.std(scores):.3f} \nWins: {wins}/{len(scores)} \nWin rate: {wins / len(scores):.1%}")
