from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI

from ai_ocr.views import router as ai_ocr_router

api = NinjaAPI(openapi_url=None)
api.add_router(prefix="demo", router=ai_ocr_router)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", api.urls),
]
