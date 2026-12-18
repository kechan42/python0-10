from ex3 import (Creature, CreatureFactory,
                 TransformCreatureFactory, TransformCapability)


def test_entity(creature: Creature) -> None:
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature,
                  TransformCapability):
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


def test_transform(factory: CreatureFactory) -> None:
    print("Testing Creature with transform capability")
    creature = factory.create_base()
    print(" base:")
    test_entity(creature)
    print(" evolved:")
    creature = factory.create_evolved()
    test_entity(creature)


if __name__ == "__main__":
    tcf = TransformCreatureFactory()
    test_transform(tcf)
