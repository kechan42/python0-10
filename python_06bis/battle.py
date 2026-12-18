from ex3 import FlameFactory, CreatureFactory, TransformCreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    base_c = factory.create_base()
    print(base_c.describe())
    print(base_c.attack())
    evolved_c = factory.create_evolved()
    print(evolved_c.describe())
    print(evolved_c.attack())


def test_battle(f1: CreatureFactory, f2: CreatureFactory) -> None:
    print("Testing battle")
    f1_c = f1.create_base()
    f2_c = f2.create_base()
    print(f1_c.describe())
    print(" vs.")
    print(f2_c.describe())
    print(" fight!")
    print(f1_c.attack())
    print(f2_c.attack())


if __name__ == "__main__":
    ff = FlameFactory()
    tcf = TransformCreatureFactory()
    test_factory(ff)
    print()
    test_factory(tcf)
    print()
    test_battle(ff, tcf)
