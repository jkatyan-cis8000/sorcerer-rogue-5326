class HUD:
    """Heads-up display for the roguelike game."""

    def __init__(self):
        """Initialize the HUD with default state."""
        self.player_hp = None
        self.player_max_hp = None
        self.monsters = []

    def update_player(self, hp: int, max_hp: int) -> None:
        """Update player HP information."""
        self.player_hp = hp
        self.player_max_hp = max_hp

    def update_monsters(self, monsters: list) -> None:
        """Update list of nearby/enemy monsters."""
        self.monsters = monsters

    def clear_monsters(self) -> None:
        """Clear monster display when no longer in combat."""
        self.monsters = []

    def render(self) -> str:
        """Render the HUD as a text string."""
        lines = []
        lines.append("=" * 40)

        if self.player_hp is not None and self.player_max_hp is not None:
            hp_bar = self._make_hp_bar(self.player_hp, self.player_max_hp)
            lines.append(f"HP: {self.player_hp}/{self.player_max_hp} {hp_bar}")

        if self.monsters:
            lines.append("-" * 40)
            lines.append("ENEMIES:")
            for monster in self.monsters:
                name = monster.get("name", "Unknown")
                hp = monster.get("hp", 0)
                max_hp = monster.get("max_hp", 0)
                attack = monster.get("attack", 0)
                hp_bar = self._make_hp_bar(hp, max_hp)
                lines.append(f"  {name}: HP {hp}/{max_hp} {hp_bar} | ATK: {attack}")

        lines.append("=" * 40)
        return "\n".join(lines)

    def _make_hp_bar(self, current: int, max_val: int, width: int = 20) -> str:
        """Create a visual HP bar."""
        if max_val <= 0:
            return ""
        fill = int((current / max_val) * width)
        bar = "#" * fill + "-" * (width - fill)
        return f"[{bar}]"
