from poke_env.player import Player, DoubleBattleOrder

class MaxDamageDoubles(Player):
    def choose_move(self, battle):
        if any(battle.force_switch):
            return self.choose_random_doubles_move(battle)
        orders = []
        for slot, mon in enumerate(battle.active_pokemon):
            if mon is None or not battle.available_moves[slot]:
                return self.choose_random_doubles_move(battle)
            best_order, best_value = None, -1.0
            for move in battle.available_moves[slot]:
                for target in battle.get_possible_showdown_targets(move, mon):
                    if target < 0:
                        continue 
                    foes = [f for f in battle.opponent_active_pokemon if f is not None]
                    if target > 0:
                        foe = battle.opponent_active_pokemon[target - 1]
                        if foe is None:
                            continue
                        value = move.base_power * foe.damage_multiplier(move)
                    else:
                        if not foes:
                            continue
                        value = move.base_power * sum(f.damage_multiplier(move) for f in foes) / len(foes)
                    if value > best_value:
                        best_order = self.create_order(move, move_target=target)
                        best_value = value
            if best_order is None:
                return self.choose_random_doubles_move(battle)
            orders.append(best_order)
        return DoubleBattleOrder(first_order=orders[0], second_order=orders[1])