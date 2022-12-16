import datetime
import os
import re
import sys
from pathlib import Path

import django
import requests
from bs4 import BeautifulSoup
from crawlingInfo import *
from dateutil.parser import parse
from dateutil.tz import gettz
from django.core.exceptions import ObjectDoesNotExist

sys.path.append(str(Path(".").absolute() / "backend"))
# We can use django settings.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")
django.setup()

from items.models import *

# 1. Need to add logic for push data to DB
# 2. Pass to next list when getting existence data, exist with LibraryCultureLink.
# 3. Need to pass 접수마감
for info in list:
    for page in range(1, 100):
        req = requests.get(info.crawling_url + str(page))

        html = req.text

        soup = BeautifulSoup(html, "html.parser")
        cultureList = soup.select(info.list_selector)
        for culture in cultureList:
            is_all_end = True
            course_dict = {}
            info_dict = info.get_dict()
            for attr in info_dict:
                if not attr in [
                    "main_url",
                    "list_url",
                    "crawling_url",
                    "list_selector",
                ]:
                    # print(attr, ":", end="")
                    if attr == "link":
                        if info_dict[attr].attrs:
                            link = info.main_url + culture.select(
                                info_dict[attr].selector
                            )[info_dict[attr].idx].attrs.get(info_dict[attr].attrs)
                            # print(link)
                            course_dict[attr] = link
                    else:
                        if isinstance(info_dict[attr], SelectorInfo):
                            text = culture.select(info_dict[attr].selector)[
                                info_dict[attr].idx
                            ].text
                            if info_dict[attr].regex:
                                try:
                                    value = re.findall(
                                        info_dict[attr].regex,
                                        culture.select(info_dict[attr].selector)[
                                            info_dict[attr].idx
                                        ].text,
                                    )[info_dict[attr].regex_index]
                                    try:
                                        if info_dict[attr].type == "int":
                                            value = int(value)
                                        if info_dict[attr].type == "datetime":
                                            value = parse(value).replace(
                                                tzinfo=gettz("Asia/Seoul")
                                            )
                                    except:
                                        pass
                                    course_dict[attr] = value
                                    # print(value)
                                except:
                                    course_dict[attr] = None
                                    # print(None)
                            else:
                                value = culture.select(info_dict[attr].selector)[
                                    info_dict[attr].idx
                                ].text
                                # print(value)
                                course_dict[attr] = value
                        else:
                            course_dict[attr] = info_dict[attr]
                            # print(info_dict[attr])
            # print()
            library_name = course_dict.pop("library_name")
            try:
                library_item = LibraryItem.objects.get(
                    link=info.list_url, name=library_name
                )
            except ObjectDoesNotExist:
                library_item = LibraryItem.objects.create(
                    name=library_name,
                    category=Item.ItemCategory.CULTURE_PROGRAM,
                    link=info.list_url,
                )
            course_end_date = course_dict.get("course_end_date")
            current_time = datetime.datetime.utcnow() + datetime.timedelta(hours=9)
            current_time.replace(tzinfo=gettz("Asia/Seoul"))
            if course_end_date.timestamp() > current_time.timestamp():
                is_all_end = False
                try:
                    librarycultureitem = LibraryCultureItem.objects.get(link=link)
                    status = course_dict.get("status")
                    if librarycultureitem.status != status:
                        librarycultureitem.status = status
                        librarycultureitem.save()
                except ObjectDoesNotExist:
                    LibraryCultureItem.objects.create(item=library_item, **course_dict)
                    print(course_dict)
        if is_all_end:
            break
        # if course_end_date.timestamp() < current_time.timestamp():
        #     break
        #   culture.select(info.library_name.selector)[info.library_name.idx]
        # print(cultureList)
print("collect_done")
