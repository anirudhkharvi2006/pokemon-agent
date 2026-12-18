import asyncio
from poke_env.player import Player, RandomPlayer

FORMAT = 'gen5doublesou'

class PrintPlayer(Player):
    def choose_move(self, battle):
        print('--- turn', battle.turn)
        for slot, mon in enumerate(battle.active_pokemon):
            if mon is None:
                print('slot', slot, 'empty')
                continue
            names = [m.id for m in battle.available_moves[slot]]
            print('slot', slot, mon.species, 'hp', round(mon.current_hp_fraction, 2), names)
        for foe in battle.opponent_active_pokemon:
            if foe is not None:
                print('foe', foe.species, 'revealed moves:', list(foe.moves.keys()))
        print('fields:', battle.fields)
        return self.choose_random_doubles_move(battle)

async def main():
    with open('teams/team_a.txt') as f:
        team = f.read()
    p1 = PrintPlayer(battle_format=FORMAT, team=team, max_concurrent_battles=1)
    p2 = PrintPlayer(battle_format=FORMAT, team=team, max_concurrent_battles=1)
    await p1.battle_against(p2,n_battles=2)

asyncio.run(main())

