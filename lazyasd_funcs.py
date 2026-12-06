"""مولّد تلقائياً — مكتبة lazyasd لـ APL.

مكتبة lazyasd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lazyasd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAZYASD_FUNCS = {
    "لازياسد_باكجراوند_مودول_بروكسي": "lazyasd.BackgroundModuleProxy",
    "لازياسد_باكجراوند_مودول_لودير": "lazyasd.BackgroundModuleLoader",
    "لازياسد_باكجراوند_مودول_لودير_شغّل": "lazyasd.BackgroundModuleLoader.run",
    "لازياسد_حمّل_مودول_ين_باكجراوند": "lazyasd.load_module_in_background",
    "لازياسد_كسول_قاموس": "lazyasd.LazyDict",
    "لازياسد_كسول_منطقي": "lazyasd.LazyBool",
    "لازياسد_كسول_وبجيكت": "lazyasd.LazyObject",
    "لازياسد_لازيبول": "lazyasd.lazybool",
    "لازياسد_لازيديكت": "lazyasd.lazydict",
    "لازياسد_لازيوبجيكت": "lazyasd.lazyobject",
}

LAZYASD_CONSTS = {
}

IMPORT_MODULES = ['lazyasd']
IMPORT_CHECK = r"(?<![\w.])(?:lazyasd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAZYASD_HELP = [
    "# lazyasd - مكتبة lazyasd للغة APL",
]

_LAZYASD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lazyasd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAZYASD_CONSTS:
        return LAZYASD_CONSTS[word]
    if word in LAZYASD_FUNCS:
        return LAZYASD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAZYASD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAZYASD_TOKEN.sub(_lazyasd_replace, text)
