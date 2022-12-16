# https://stackoverflow.com/questions/15535655/optional-arguments-in-initializer-of-python-class
class SelectorInfo:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)


class CrawlingInfo:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)
        # self.main_url = kwargs["main_url"]
        # self.crawling_url = kwargs["crawling_url"]
        # self.culture_list_selector = kwargs["culture_list_selector"]
        # self.selectors = kwargs

    def get_dict(self):
        return self.__dict__


list = [
    CrawlingInfo(
        main_url="https://lib.bukgu.gwangju.kr",
        list_url="https://lib.bukgu.gwangju.kr/main/cultureReq.do?PID=0401",
        crawling_url="https://lib.bukgu.gwangju.kr/main/cultureReq.do?PID=0401&searchText=&iType=&page=",
        list_selector="table tbody tr",
        library_name=SelectorInfo(selector="td span", idx=0, regex=""),
        title=SelectorInfo(selector="td a", idx=0, regex=""),
        course_start_date=SelectorInfo(selector="td p", idx=0, regex=r"\d{4}-\d{2}-\d{2}", regex_index=0, type="datetime"),
        course_end_date=SelectorInfo(selector="td p", idx=0, regex=r"\d{4}-\d{2}-\d{2}", regex_index=1, type="datetime"),
        target=SelectorInfo(selector="td", idx=2, regex="\t*(.+)\r", regex_index=0),
        total_number=SelectorInfo(selector="td", idx=2, regex="\s*(\d*)\명", regex_index=0, type="int"),
        waiting_number=SelectorInfo(selector="td", idx=2, regex="\s*(\d*)\명", regex_index=1, type="int"),
        current_total_number=SelectorInfo(selector="td", idx=3, regex="\s*(\d*)\명", regex_index=0, type="int"),
        current_waiting_number=SelectorInfo(selector="td", idx=3, regex="\s*(\d*)\명", regex_index=1, type="int"),
        status=SelectorInfo(selector="td", idx=4, regex="\s*(\w+)\s", regex_index=0),
        link=SelectorInfo(selector="td a", idx=0, attrs="href"),
    ),
    CrawlingInfo(
        main_url="https://citylib.gwangju.kr",
        list_url="https://citylib.gwangju.kr/main/clturReq/MD/",
        crawling_url="https://citylib.gwangju.kr/main/clturReq/MD/",
        list_selector=".cultureList>ul>li",
        library_name="무등도서관",
        title=SelectorInfo(selector=".title", idx=0, regex=""),
        enrollment_start_date=SelectorInfo(selector=".subTitle", idx=2, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=0, type="datetime"),
        enrollment_end_date=SelectorInfo(selector=".subTitle", idx=2, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=1, type="datetime"),
        course_start_date=SelectorInfo(selector=".subTitle", idx=0, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=0, type="datetime"),
        course_end_date=SelectorInfo(selector=".subTitle", idx=0, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=1, type="datetime"),
        target=SelectorInfo(selector=".subTitle", idx=1, regex="\: (.+)", regex_index=0),
        total_number=SelectorInfo(selector=".subTitle", idx=1, regex="\s*(\d*)\명", regex_index=0, type="int"),
        current_total_number=SelectorInfo(selector="font", idx=0, regex="\s*(\d*)\명", regex_index=0, type="int"),
        status=SelectorInfo(selector=".cultureSta", idx=0, regex="\s*(\w+)\s", regex_index=0),
        link=SelectorInfo(selector="a", idx=0, attrs="href"),
    ),
    CrawlingInfo(
        main_url="https://citylib.gwangju.kr",
        list_url="https://citylib.gwangju.kr/main/clturReq/SJ/",
        crawling_url="https://citylib.gwangju.kr/main/clturReq/SJ/",
        list_selector=".cultureList>ul>li",
        library_name="사직도서관",
        title=SelectorInfo(selector=".title", idx=0, regex=""),
        enrollment_start_date=SelectorInfo(selector=".subTitle", idx=2, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=0, type="datetime"),
        enrollment_end_date=SelectorInfo(selector=".subTitle", idx=2, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=1, type="datetime"),
        course_start_date=SelectorInfo(selector=".subTitle", idx=0, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=0, type="datetime"),
        course_end_date=SelectorInfo(selector=".subTitle", idx=0, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=1, type="datetime"),
        target=SelectorInfo(selector=".subTitle", idx=1, regex="\: (.+)", regex_index=0),
        total_number=SelectorInfo(selector=".subTitle", idx=1, regex="\s*(\d*)\명", regex_index=0, type="int"),
        current_total_number=SelectorInfo(selector="font", idx=0, regex="\s*(\d*)\명", regex_index=0, type="int"),
        status=SelectorInfo(selector=".cultureSta", idx=0, regex="\s*(\w+)\s", regex_index=0),
        link=SelectorInfo(selector="a", idx=0, attrs="href"),
    ),
    CrawlingInfo(
        main_url="https://citylib.gwangju.kr",
        list_url="https://citylib.gwangju.kr/main/clturReq/SS/",
        crawling_url="https://citylib.gwangju.kr/main/clturReq/SS/",
        list_selector=".cultureList>ul>li",
        library_name="산수도서관",
        title=SelectorInfo(selector=".title", idx=0, regex=""),
        enrollment_start_date=SelectorInfo(selector=".subTitle", idx=2, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=0, type="datetime"),
        enrollment_end_date=SelectorInfo(selector=".subTitle", idx=2, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=1, type="datetime"),
        course_start_date=SelectorInfo(selector=".subTitle", idx=0, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=0, type="datetime"),
        course_end_date=SelectorInfo(selector=".subTitle", idx=0, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=1, type="datetime"),
        target=SelectorInfo(selector=".subTitle", idx=1, regex="\: (.+)", regex_index=0),
        total_number=SelectorInfo(selector=".subTitle", idx=1, regex="\s*(\d*)\명", regex_index=0, type="int"),
        current_total_number=SelectorInfo(selector="font", idx=0, regex="\s*(\d*)\명", regex_index=0, type="int"),
        # FIXME:Add waiting_number
        status=SelectorInfo(selector=".cultureSta", idx=0, regex="\s*(\w+)\s", regex_index=0),
        link=SelectorInfo(selector="a", idx=0, attrs="href"),
    ),
    CrawlingInfo(
        main_url="https://citylib.gwangju.kr",
        list_url="https://citylib.gwangju.kr/main/clturReq/DD/",
        crawling_url="https://citylib.gwangju.kr/main/clturReq/DD/",
        list_selector=".cultureList>ul>li",
        library_name="디지털정보",
        title=SelectorInfo(selector=".title", idx=0, regex=""),
        enrollment_start_date=SelectorInfo(selector=".subTitle", idx=2, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=0, type="datetime"),
        enrollment_end_date=SelectorInfo(selector=".subTitle", idx=2, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=1, type="datetime"),
        course_start_date=SelectorInfo(selector=".subTitle", idx=0, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=0, type="datetime"),
        course_end_date=SelectorInfo(selector=".subTitle", idx=0, regex=r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", regex_index=1, type="datetime"),
        target=SelectorInfo(selector=".subTitle", idx=1, regex="\: (.+)", regex_index=0),
        total_number=SelectorInfo(selector=".subTitle", idx=1, regex="\s*(\d*)\명", regex_index=0, type="int"),
        current_total_number=SelectorInfo(selector="font", idx=0, regex="\s*(\d*)\명", regex_index=0, type="int"),
        # FIXME:Add waiting_number
        status=SelectorInfo(selector=".cultureSta", idx=0, regex="\s*(\w+)\s", regex_index=0),
        link=SelectorInfo(selector="a", idx=0, attrs="href"),
    ),
]
