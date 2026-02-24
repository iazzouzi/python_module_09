from pydantic import BaseModel, Field, ValidationError
from typing import Optional
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(le=20, ge=1)
    power_level: float = Field(le=100.0, ge=0.0)
    oxygen_level: float = Field(le=100.0, ge=0.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def main():
    print("========================================")
    try:
        space_station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(
                2024, 5, 1, 14, 30
            ),
            notes="Regular maintenance completed.",
        )
    except ValidationError as e:
        print(e.errors()[0]['msg'])
    else:
        print("Valid station created:")
        print(f"ID: {space_station.station_id}")
        print(f"Name: {space_station.name}")
        print(f"Crew: {space_station.crew_size} people")
        print(f"Power: {space_station.power_level}%")
        print(f"Oxygen: {space_station.oxygen_level}%")
        status = (
            "Operational"
            if space_station.is_operational
            else "Not Operational"
        )
        print(f"Status: {status}")

    print("\n========================================")
    print("Expected validation error:")
    try:
        SpaceStation(
            station_id="ISS674",
            name="Europa Research Station",
            crew_size=26,
            power_level=96.0,
            oxygen_level=60.9,
            last_maintenance=datetime(
                2024, 5, 1, 14, 30
            ),
        )
    except ValidationError as e:
        print(e.errors()[0]['msg'])


print("Space Station Data Validation")
main()
