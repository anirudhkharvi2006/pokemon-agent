import asyncio
from poke_env.player import RandomPlayer
from agents.baselines import MaxDamageDoubles

FORMAT = 'gen5doublesou'  

async def main():
    with open('teams/team_a.txt') as f:
        team = f.read()
    p1 = MaxDamageDoubles(battle_format=FORMAT, team=team, max_concurrent_battles=1)
    p2 = RandomPlayer(battle_format=FORMAT, team=team, max_concurrent_battles=1)
    await p1.battle_against(p2, n_battles=100)
    print('max-damage won', p1.n_won_battles, 'of', p1.n_finished_battles)

asyncio.run(main())