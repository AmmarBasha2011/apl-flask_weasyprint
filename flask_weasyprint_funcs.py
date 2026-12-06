"""مولّد تلقائياً — مكتبة flask_weasyprint لـ APL.

مكتبة flask_weasyprint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_weasyprint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_WEASYPRINT_FUNCS = {
    "فلاسك_ويسيبرينت_CSS": "flask_weasyprint.CSS",
    "فلاسك_ويسيبرينت_HTML": "flask_weasyprint.HTML",
    "فلاسك_ويسيبرينت_ريندير_بدف": "flask_weasyprint.render_pdf",
    "فلاسك_ويسيبرينت_ماك_فلاسك_ورل_ديسباتشير": "flask_weasyprint.make_flask_url_dispatcher",
    "فلاسك_ويسيبرينت_ماك_ورل_فيتشير": "flask_weasyprint.make_url_fetcher",
}

FLASK_WEASYPRINT_CONSTS = {
    "فلاسك_ويسيبرينت_فيرسيون": "flask_weasyprint.VERSION",
}

IMPORT_MODULES = ['flask_weasyprint']
IMPORT_CHECK = r"(?<![\w.])(?:flask_weasyprint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_WEASYPRINT_HELP = [
    "# flask_weasyprint - مكتبة flask_weasyprint للغة APL",
]

_FLASK_WEASYPRINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_weasyprint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_WEASYPRINT_CONSTS:
        return FLASK_WEASYPRINT_CONSTS[word]
    if word in FLASK_WEASYPRINT_FUNCS:
        return FLASK_WEASYPRINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_WEASYPRINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_WEASYPRINT_TOKEN.sub(_flask_weasyprint_replace, text)
