from django.conf import settings
from django.utils import timezone
from ninja import Router
from ninja.responses import Response
from pydantic_ai import Agent
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.providers.anthropic import AnthropicProvider

from .models import VehicleEligibility, VehicleEligibilityRequest
from .prompts import vehicle_eligibility_system_prompt

router = Router()


@router.post("/v1/check_vehicle_eligibility")
def check_vehicle_eligibility(request, payload: VehicleEligibilityRequest):
    model = AnthropicModel(
        model_name="claude-3-5-haiku-latest",
        provider=AnthropicProvider(api_key=settings.ANTHROPIC_API_KEY),
    )

    agent = Agent(
        model=model,
        system_prompt=vehicle_eligibility_system_prompt,
    )

    @agent.system_prompt
    def add_todays_datetime() -> str:
        return f"The date and time today is {timezone.now()}"

    result = agent.run_sync(
        payload.vehicle_details,
        output_type=VehicleEligibility,
    )

    return Response({"output": result.output.model_dump()})
