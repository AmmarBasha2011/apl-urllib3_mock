"""مولّد تلقائياً — مكتبة urllib3_mock لـ APL.

مكتبة urllib3_mock للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية urllib3_mock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

URLLIB3_MOCK_FUNCS = {
    "ورليب_3_موك_استدعاء": "urllib3_mock.Call",
    "ورليب_3_موك_استدعاء_قائمة": "urllib3_mock.CallList",
    "ورليب_3_موك_استدعاء_قائمة_أضف": "urllib3_mock.CallList.add",
    "ورليب_3_موك_جلب_ورابيد": "urllib3_mock.get_wrapped",
    "ورليب_3_موك_ريسبونسيس": "urllib3_mock.Responses",
    "ورليب_3_موك_ريسبونسيس_أضف": "urllib3_mock.Responses.add",
    "ورليب_3_موك_ريسبونسيس_أضف_رد_نداء": "urllib3_mock.Responses.add_callback",
    "ورليب_3_موك_ريسبونسيس_إيقاف": "urllib3_mock.Responses.stop",
    "ورليب_3_موك_ريسبونسيس_بدء": "urllib3_mock.Responses.start",
    "ورليب_3_موك_ريسبونسيس_ريسيت": "urllib3_mock.Responses.reset",
    "ورليب_3_موك_ريسبونسيس_فعّل": "urllib3_mock.Responses.activate",
    "ورليب_3_موك_ريكويست": "urllib3_mock.Request",
}

URLLIB3_MOCK_CONSTS = {
    "ورليب_3_موك_ريسبونسيس_GET": "urllib3_mock.Responses.GET",
    "ورليب_3_موك_ريسبونسيس_HEAD": "urllib3_mock.Responses.HEAD",
    "ورليب_3_موك_ريسبونسيس_PATCH": "urllib3_mock.Responses.PATCH",
    "ورليب_3_موك_ريسبونسيس_POST": "urllib3_mock.Responses.POST",
    "ورليب_3_موك_ريسبونسيس_PUT": "urllib3_mock.Responses.PUT",
    "ورليب_3_موك_ريسبونسيس_احذف": "urllib3_mock.Responses.DELETE",
    "ورليب_3_موك_ريسبونسيس_خيارات": "urllib3_mock.Responses.OPTIONS",
}

IMPORT_MODULES = ['urllib3_mock']
IMPORT_CHECK = r"(?<![\w.])(?:urllib3_mock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

URLLIB3_MOCK_HELP = [
    "# urllib3_mock - مكتبة urllib3_mock للغة APL",
]

_URLLIB3_MOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _urllib3_mock_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in URLLIB3_MOCK_CONSTS:
        return URLLIB3_MOCK_CONSTS[word]
    if word in URLLIB3_MOCK_FUNCS:
        return URLLIB3_MOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def URLLIB3_MOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _URLLIB3_MOCK_TOKEN.sub(_urllib3_mock_replace, text)
