"""مولّد تلقائياً — مكتبة snipe لـ APL.

مكتبة snipe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snipe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNIPE_FUNCS = {
    "مكتبة_بيناري_مسار": "snipe.binary_path",
    "مكتبة_تشيك": "snipe.check",
    "مكتبة_روليس_فور": "snipe.rules_for",
    "مكتبة_فورمات": "snipe.format",
    "مكتبة_فيكس": "snipe.fix",
    "مكتبة_ينفيرونمينت": "snipe.environment",
}

SNIPE_CONSTS = {
}

IMPORT_MODULES = ['snipe']
IMPORT_CHECK = r"(?<![\w.])(?:snipe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNIPE_HELP = [
    "# snipe - مكتبة snipe للغة APL",
]

_SNIPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snipe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNIPE_CONSTS:
        return SNIPE_CONSTS[word]
    if word in SNIPE_FUNCS:
        return SNIPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNIPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNIPE_TOKEN.sub(_snipe_replace, text)
