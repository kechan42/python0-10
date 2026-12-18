from ex3 import CreatureFactory, TransformCreatureFactory, FlameFactory, TransformCapability

def test_transform(factory: CreatureFactory):
    print("Testing Creature with transform capability")
    creature = factory.create_base()
    print(" base:")
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature, TransformCapability):
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())
    print(" evolved:")
    creature = factory.create_evolved()
    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.revert())

if __name__ == "__main__":
    tcf = TransformCreatureFactory()
    test_transform(tcf)