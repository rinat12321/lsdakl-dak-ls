class Hero:
    def __init__(self, name: str, health: int = 100, attack_power: int = 20) -> None:
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def strike(self, target: "Hero") -> None:
        target.health -= self.attack_power


knight = Hero("Arthur", 100, 20)
rogue = Hero("Robin", 80, 15)

knight.strike(rogue)
rogue.strike(knight)

print(f"{knight.name}: {knight.health}")
print(f"{rogue.name}: {rogue.health}")
