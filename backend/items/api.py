from datetime import datetime
from typing import List

from django.utils import timezone
from ninja import ModelSchema, Router
from ninja.pagination import PageNumberPagination, paginate

from .models import *

router = Router()


class LibraryItemSchema(ModelSchema):
    class Config:
        model = LibraryItem
        model_fields = "__all__"


class LibraryCultureItemSchema(ModelSchema):
    item_name: str
    item_category: int
    item_link: str
    course_start_date: datetime

    class Config:
        json_encoders = {
            datetime: lambda v: v.timestamp(),
        }
        model = LibraryCultureItem
        model_fields = "__all__"


@router.get("/", response=List[LibraryCultureItemSchema])
@paginate(PageNumberPagination, page_size=5)
def list_events(request):
    return LibraryCultureItem.objects.all()
    # return LibraryCultureItem.objects.exclude(status__icontains="접수마감").exclude(
    #     course_end_date__lt=timezone.now()
    # )
