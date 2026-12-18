from ex3 import (Creature, FlameFactory,
                 CreatureFactory, TransformCreatureFactory)

from ex4 import (StrategyError, AggressiveStrategy,
                 BattleStrategy, NormalStrategy)


def battle(factions:
           list[tuple[CreatureFactory, BattleStrategy]]) -> None:

    fighters: list[tuple[Creature, BattleStrategy]] = []
    hf: list[str] = []

    try:
        for factory, strategy in factions:
            creature = factory.create_base()
            fighters.append((creature, strategy))

        for creature, strategy in fighters:
            cs = (f"({creature.get_name()}+"
                  f"{strategy.get_strat_name()})")
            hf.append(cs)
        print(" [ ", end='')
        for i in range(len(hf)):
            if (i != len(hf) - 1):
                print(hf[i] + ", ", end='')
            else:
                print(hf[i], end='')
        print(" ]")

        print("*** Tournament ***")
        print(f"{len(factions)} opponents involved\n")

        for i in range(len(fighters)):
            for j in range(i + 1, len(fighters)):
                print("* Battle *")
                print(fighters[i][0].describe())
                print(" vs.")
                print(fighters[j][0].describe())
                print(" now fight!")
                fighters[i][1].act(fighters[i][0])
                fighters[j][1].act(fighters[j][0])

    except StrategyError as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    ff = FlameFactory()
    tcf = TransformCreatureFactory()
    print("Tournament 0 (basic)")
    fight = [(ff, NormalStrategy()),
             (tcf, AggressiveStrategy())]
    battle(fight)

    print("\nTournament 1 (error)")
    fight = [(tcf, AggressiveStrategy()),
             (ff, AggressiveStrategy())]
    battle(fight)
