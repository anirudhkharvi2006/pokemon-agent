import asyncio
from poke_env.player import RandomPlayer

FORMAT = 'gen5doublesou'

async def main():
    with open('teams/team_a.txt') as f:
        team1 = f.read()
    with open('teams/team_a.txt') as f:
        team2 = f.read()
    p1 = RandomPlayer(battle_format=FORMAT, team = team1, max_concurrent_battles=1)
    p2 = RandomPlayer(battle_format=FORMAT, team = team2, max_concurrent_battles=1)
    await p1.battle_against(p2, n_battles=50)
    print('p1 won', p1.n_won_battles, 'of', p1.n_finished_battles)

asyncio.run(main())