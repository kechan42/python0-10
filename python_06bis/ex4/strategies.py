import abc
from ex3 import Creature, TransformCapability


class StrategyError(Exception):
    pass


class BattleStrategy(abc.ABC):
    def __init__(self, strat_name: str) -> None:
        self._strat_name: str = strat_name

    @abc.abstractmethod
    def act(self, creature: Creature) -> None:
        pass

    @abc.abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    def get_strat_name(self) -> str:
        return self._strat_name


class NormalStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__("Normal")

    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__("Aggressive")

    def is_valid(self, creature: Creature) -> bool:
        if not isinstance(creature,
                          TransformCapability):
            return False
        return True

    def act(self, creature: Creature) -> None:
        if self.is_valid(creature):
            assert isinstance(creature, TransformCapability)
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())
        else:
            raise StrategyError("Invalid Creature "
                                f"'{creature.get_name()}' "
                                "for this aggressive strategy")
