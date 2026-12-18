import abc
from ex3 import Creature, TransformCapability


class StrategyError(Exception):
    pass


class BattleStrategy(abc.ABC):
    def __init__(self, strat_name: str) -> None:
        self.strat_name: str = strat_name

    @abc.abstractmethod
    def act(self, creature: Creature) -> None:
        pass

    @abc.abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__(strat_name)
        self.strat_name = "Normal"

    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__(strat_name)
        self.strat_name = "Aggressive"

    def is_valid(self, creature: Creature) -> bool:
        if not isinstance(creature,
                          TransformCapability):
            return False
        return True

    def act(self, creature: Creature) -> None:
        if isinstance(creature, TransformCapability):
            if self.is_valid(creature):
                print(creature.transform())
                print(creature.attack())
                print(creature.revert())
        else:
            raise StrategyError(f"Invalid Creature "
                                f"'{creature.get_name()}' "
                                "for this aggressive strategy")
