# Create your Pydantic Models here.
# NOTE: These will not create database migrations
from pydantic import BaseModel, Field


class VehicleEligibilityRequest(BaseModel):
    vehicle_details: str = Field(
        ...,
        description="Free-text vehicle details to evaluate for eligibility.",
    )


class VehicleEligibility(BaseModel):
    is_eligible: bool = Field(
        ...,
        description="Whether the vehicle is eligible based on the provided details.",
    )
