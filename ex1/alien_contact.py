from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum
from typing import Optional


class ContactType(Enum):
    RADIO: str = "radio"
    VISUAL: str = "visual"
    PHYSICAL: str = "physical"
    TELEPATHIC: str = "telepathic"


class AlienContact(BaseModel):

    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(le=10.0, ge=0.0)
    duration_minutes: int = Field(le=1440, ge=1)
    witness_count: int = Field(le=100, ge=1)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def rules(model):
        if not model.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        if (
            model.contact_type is ContactType.PHYSICAL
            and not model.is_verified
        ):
            raise ValueError("Physical contact must be verified")
        if (
            model.contact_type is ContactType.TELEPATHIC
            and model.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        if model.signal_strength > 7.0 and not model.message_received:
            raise ValueError(
                "Strong signal must have a message received"
            )
        return model


def main():
    print("======================================")
    print("Valid contact report:")
    try:
        alien_contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime(2024, 5, 1, 14, 30),
            location="Area 51, Nevada",
            contact_type=ContactType.RADIO,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received=(
                "Greetings from Zeta Reticuli"
            ),
        )
    except ValidationError as e:
        print(e.errors()[0]['msg'].split(', ')[1])
    else:
        print(f"ID: {alien_contact.contact_id}")
        print(f"Type: {alien_contact.contact_type.value}")
        print(f"Location: {alien_contact.location}")
        print(f"Signal: {alien_contact.signal_strength}/10")
        print(f"Duration: {alien_contact.duration_minutes} minutes")
        print(f"Witnesses: {alien_contact.witness_count}")
        print(f"Message: '{alien_contact.message_received}'")

    print("\n======================================")
    print("Expected validation error:")
    try:
        AlienContact(contact_id="AC_2024_006",
                     timestamp=datetime(2023, 6, 9, 10, 49),
                     location="Roswell, New Mexico",
                     contact_type=ContactType.TELEPATHIC,
                     signal_strength=9.0,
                     duration_minutes=69,
                     witness_count=1)
    except ValidationError as e:
        print(e.errors()[0]['msg'].split(', ')[1])


print("Alien Contact Log Validation")
main()
