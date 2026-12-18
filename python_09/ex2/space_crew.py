from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum


class Rank(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def check_rules(self) -> "SpaceMission":
        exp: int = 0
        half_exp: bool = False
        yescom: bool = False
        yescap: bool = False
        afk: bool = False

        for member in self.crew:
            if member.years_experience >= 5:
                exp += 1
            if member.rank == Rank.commander:
                yescom = True
            if member.rank == Rank.captain:
                yescap = True
            if not member.is_active:
                afk = True
        if (exp / len(self.crew) >= 0.5):
            half_exp = True

        if not self.mission_id.startswith("M"):
            raise ValueError('Mission ID must start with "M"')
        if (not yescom) and (not yescap):
            raise ValueError("Mission must have at least one "
                             "Commander or Captain")
        if self.duration_days > 365 and not half_exp:
            raise ValueError("Long missions (> 365 days) "
                             "need 50% experienced crew "
                             "(5+ years)")
        if afk:
            raise ValueError('All crew members must be active')
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    sarah = CrewMember(
                    member_id="AM-01",
                    name="Sarah Connor",
                    rank=Rank.commander,
                    age=24,
                    specialization="Mission Command",
                    years_experience=7)

    john = CrewMember(
                    member_id="AM-02",
                    name="John Smith",
                    rank=Rank.lieutenant,
                    age=29,
                    specialization="Navigation",
                    years_experience=5)

    alice = CrewMember(
                    member_id="AM-03",
                    name="Alice Johnson",
                    rank=Rank.officer,
                    age=22,
                    specialization="Engineering",
                    years_experience=3)

    mission1 = SpaceMission(mission_id="M2024_MARS",
                            mission_name="Mars Colony Establishment",
                            destination="Mars",
                            launch_date=datetime(2024, 12, 25),
                            duration_days=900,
                            budget_millions=2500.0,
                            crew=[sarah, john, alice])

    print(f"Mission: {mission1.mission_name}")
    print(f"ID: {mission1.mission_id}")
    print(f"Destination: {mission1.destination}")
    print(f"Duration: {mission1.duration_days} days")
    print(f"Budget: ${mission1.budget_millions}M")
    print(f"Crew size: {len(mission1.crew)}")
    print("Crew members:")
    for i in range(len(mission1.crew)):
        print(f"- {mission1.crew[i].name} "
              f"({mission1.crew[i].rank.value}) - "
              f"{mission1.crew[i].specialization}")

    print("\n=========================================")
    print("Expected validation error:")
    daniel = CrewMember(member_id="AM-01",
                        name="Sarah Connor",
                        rank=Rank.lieutenant,
                        age=24,
                        specialization="Mission Command",
                        years_experience=7)

    emily = CrewMember(
                        member_id="AM-02",
                        name="John Smith",
                        rank=Rank.officer,
                        age=29,
                        specialization="Navigation",
                        years_experience=5)

    falco = CrewMember(
                        member_id="AM-03",
                        name="Alice Johnson",
                        rank=Rank.cadet,
                        age=22,
                        specialization="Engineering",
                        years_experience=3)
    try:
        SpaceMission(
                    mission_id="M2030_EUROPA",
                    mission_name="Europa Landing",
                    destination="Europa",
                    launch_date=datetime(2030, 5, 23),
                    duration_days=200,
                    budget_millions=10000.0,
                    crew=[daniel, emily, falco])
    except ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
