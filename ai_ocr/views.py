# Create your views here.
import base64

from django.conf import settings
from django.utils import timezone
from ninja import Router
from ninja.responses import Response
from pydantic_ai import Agent, ImageUrl
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider

from .guidelines import valid_id_file_guidelines
from .models import ValidIdFileModel

router = Router()


@router.post("/v1/read_valid_id")
def read_valid_id(request):
    model = OpenAIModel(
        model_name="gpt-4o-mini",
        provider=OpenAIProvider(api_key=settings.OPENAI_API_KEY),
    )
    image_file = request.FILES.get("image_file", None)
    if not image_file:
        return Response({"detail": "Image not found"}, status=400)

    encoded_image = base64.b64encode(image_file.read()).decode("utf-8")
    image_url = f"data:image/png;base64,{encoded_image}"
    SYSTEM_PROMPT = """
            You are a data extraction agent. 
            Your task is to extract information from the image provided.
            Please provide the extracted information in JSON format.
            DO NOT INCLUDE ANY OTHER INFORMATION IN THE TEXT, ONLY WHATEVER IS EXTRACTED, IF ANY.
            DO NOT CREATE ANY INFORMATION OTHER THAN THE EXTRACTED DATA NO DEFAULTS ARE ALLOWED.
        """

    agent = Agent(
        model=model,
        system_prompt=SYSTEM_PROMPT,
    )

    @agent.system_prompt
    def add_todays_datetime() -> str:
        return f"The date and time today is {timezone.now()}"

    valid_id_guidelines = valid_id_file_guidelines
    result = agent.run_sync(
        [ImageUrl(image_url)],
        deps=valid_id_guidelines,
        output_type=ValidIdFileModel,
    )

    return Response({"output": result.output})
