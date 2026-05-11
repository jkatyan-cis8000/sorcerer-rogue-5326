from typing import Dict, List, Tuple


class CombatResolver:
    """Handles combat between player and monsters."""

    def __init__(self):
        self.last_combat_result = None

    def resolve_combat(self, player, monster) -> dict:
        """Resolve combat when player touches a monster.
        
        Args:
            player: Player object with hp attribute
            monster: Monster object with attack attribute
            
        Returns:
            dict with updated player state and combat info
        """
        damage = monster.attack
        player.hp = max(0, player.hp - damage)
        
        result = {
            'damaged': True,
            'damage_dealt': damage,
            'player_hp_after': player.hp,
            'monster_position': (monster.x, monster.y),
            'monster_attack': monster.attack
        }
        
        self.last_combat_result = result
        return result

    def get_monster_stats(self, monster) -> Dict[str, int]:
        """Get monster stats for UI display.
        
        Args:
            monster: Monster object
            
        Returns:
            dict with monster hp and attack values
        """
        return {
            'hp': monster.hp,
            'attack': monster.attack
        }

    def get_combat_result(self) -> dict:
        """Get the result of the last combat resolution."""
        return self.last_combat_result
