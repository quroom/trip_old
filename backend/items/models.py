from django.db import models


# Create your models here.
class Item(models.Model):
    class ItemCategory(models.IntegerChoices):
        ETC = 0
        CULTURE_PROGRAM = 1
        EVENT = 2
        PLACE = 3
        CULTURE_PLACE = 4
        KIDS_RESTAURANT = 5
        KIDS_FOREST = 6
        KIDS_BOARDGAME = 7
        BEST_RESTAURANT = 8
        KIDS_CAFE = 9
        BOARDGAME_CAFE = 10
        KIDS_SPORTS_ACADEMY = 11
        KIDS_ARTS_ACADEMY = 12
        KIDS_KOR_ACADEMY = 13
        KIDS_MATH_ACADEMY = 14
        KIDS_ENG_ACADEMY = 15

    category = models.PositiveSmallIntegerField(choices=ItemCategory.choices)
    name = models.CharField(max_length=50)

    class Meta:
        abstract = True


# 무등 / 산수
# 일곡 / 운암 / 중흥
# 도서관문화정보
class LibraryItem(Item):
    # 도서관 문화정보리스트 링크(크롤링 목록 링크)
    link = models.URLField(max_length=200)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["name", "link"], name="unique_name_link")
        ]


# 도서관문화정보(문화교육 많음), 과학관/아문당 문화교육. 행사,
# 가볼만한곳, 문화시설, 맛집, 유아숲, 보드게임정보, 키즈카페, 예체능학원/교습소 정보, 보드게임카페
class LibraryCultureItem(models.Model):
    class StatusCategory(models.IntegerChoices):
        END = -1
        SCHEDULED = 0
        ACCEPTING = 1
        WAITING_RECEPTION = 2

    updated_at = models.DateTimeField(auto_now=True)
    item = models.ForeignKey(LibraryItem, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    # detail_place = models.CharField(max_length=50)
    enrollment_start_date = models.DateTimeField(
        null=True, auto_now=False, auto_now_add=False
    )
    enrollment_end_date = models.DateTimeField(
        null=True, auto_now=False, auto_now_add=False
    )
    course_start_date = models.DateTimeField(auto_now=False, auto_now_add=False)
    course_end_date = models.DateTimeField(auto_now=False, auto_now_add=False)
    target = models.CharField(max_length=50)
    total_number = models.PositiveSmallIntegerField(null=True)
    waiting_number = models.PositiveSmallIntegerField(null=True)
    current_total_number = models.PositiveSmallIntegerField()
    current_waiting_number = models.PositiveSmallIntegerField(null=True)
    # TODO: Add integer status for ordering.
    status = models.SmallIntegerField(choices=StatusCategory.choices)
    # status_char = models.CharField(max_length=50)
    link = models.URLField(unique=True, max_length=200)

    class Meta:
        ordering = ["-status"]

    @property
    def item_category(self):
        return self.item.category

    @property
    def item_name(self):
        return self.item.name

    @property
    def item_link(self):
        return self.item.link
