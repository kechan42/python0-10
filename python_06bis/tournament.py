from ex3 import (Creature, FlameFactory,
                 CreatureFactory, TransformCreatureFactory)

from ex4 import (StrategyError, AggressiveStrategy,
                 BattleStrategy, NormalStrategy)


def battle(creatures:
           list[tuple[CreatureFactory, BattleStrategy]]) -> None:

    fighters: list[Creature] = []
    try:
        for element in creatures:
            for factory, strategy in element:
                creature = factory.create_base()
                fighters.append((creature, strategy))
        print("\n*** Tournament ***")
        print(f"{len(creatures)} opponents involved\n")


        for i in range(len(fighters)):
            for j in range(i + 1, len(fighters)):
                print("* Battle *")
                print(fighters[i][0].describe())
                print(" vs.")
                print(fighters[j][0].describe())
                print(" now fight!")
                print("")

    except StrategyError as e:
        print("Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    print("Tournament 0 (basic)")

    normal = NormalStrategy()
    aggressive = AggressiveStrategy()
    flameling = FlameFactory().create_base()
    shiftling = TransformCreatureFactory().create_base()
    fight = [(flameling, Normal), (shiftling, Aggressive)]