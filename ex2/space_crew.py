from pydantic import BaseModel, ValidationError, Field, model_validator
from enum import Enum
from datetime import datetime
from typing import List


class Rank(Enum):
    CADET: str = "cadet"
    OFFICER: str = "officer"
    LIEUTENANT: str = "lieutenant"
    CAPTAIN: str = "captain"
    COMMANDER: str = "commander"


class CrewMember(BaseModel):

    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(le=80, ge=18)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(le=50, ge=0)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):

    mission_id: str = Field(max_length=15, min_length=5)
    mission_name: str = Field(max_length=100, min_length=3)
    destination: str = Field(max_length=50, min_length=3)
    launch_date: datetime
    duration_days: int = Field(le=3650, ge=1)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(le=10000.0, ge=1.0)

    @model_validator(mode='after')
    def rules(model):
        if not model.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        flag = 1
        for crew_member in model.crew:
            if (
                crew_member.rank is Rank.COMMANDER
                or crew_member.rank is Rank.CAPTAIN
            ):
                flag = 0
        if flag:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )
        experienced_crews = 0
        if model.duration_days > 365:
            for crew_member in model.crew:
                if crew_member.years_experience >= 5:
                    experienced_crews += 1
            if experienced_crews < len(model.crew) / 2:
                raise ValueError(
                    "Mission with duration over 365 days must have at least "
                    "half of the crew with 5+ years of experience"
                )
        for crew_member in model.crew:
            if not crew_member.is_active:
                raise ValueError("All crew members must be active")
        return model


def main():
    print("=========================================")
    print("Valid mission created:")
    try:
        crew = [
            CrewMember(
                member_id="CM001",
                name="Sarah Connor",
                rank=Rank.COMMANDER,
                age=43,
                specialization="Mission Command",
                years_experience=19
            ),
            CrewMember(
                member_id="CM002",
                name="John Smith",
                rank=Rank.LIEUTENANT,
                age=35,
                specialization="Navigation",
                years_experience=8
            ),
            CrewMember(
                member_id="CM003",
                name="Alice Johnson",
                rank=Rank.OFFICER,
                age=29,
                specialization="Engineering",
                years_experience=5
            )
        ]

        space_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime(2024, 1, 15),
            duration_days=900,
            crew=crew,
            budget_millions=2500.0
        )
    except ValidationError as e:
        print(e.errors()[0]['msg'].split(', ')[1])
    else:
        print(f"Mission: {space_mission.mission_name}")
        print(f"ID: {space_mission.mission_id}")
        print(f"Destination: {space_mission.destination}")
        print(f"Duration: {space_mission.duration_days} days")
        print(f"Budget: ${space_mission.budget_millions}M")
        print(f"Crew size: {len(space_mission.crew)}")
        print("Crew members:")
    for crew_member in space_mission.crew:
        print(
            f"- {crew_member.name} ({crew_member.rank.value}) - "
            f"{crew_member.specialization}"
        )

    print("\n=========================================")
    print("Expected validation error:")
    try:
        crew = [
            CrewMember(
                member_id="CM003",
                name="Anna Jones",
                rank=Rank.CADET,
                age=35,
                specialization="Communications",
                years_experience=19
            ),
            CrewMember(
                member_id="CM012",
                name=" John Hernandez",
                rank=Rank.LIEUTENANT,
                age=36,
                specialization="Science Officer",
                years_experience=22
            ),
            CrewMember(
                member_id="CM023",
                name=" Michael Johnson",
                rank=Rank.OFFICER,
                age=54,
                specialization="Research",
                years_experience=30
            )
        ]

        space_mission = SpaceMission(
            mission_id="M2024_SUN",
            mission_name="Solar Observatory Research Mission",
            destination="Solar Observatory",
            launch_date=datetime(2024, 3, 30),
            duration_days=451,
            crew=crew,
            budget_millions=2500.0
        )
    except ValidationError as e:
        print(e.errors()[0]['msg'].split(', ')[1])


print("Space Mission Crew Validation")
main()
