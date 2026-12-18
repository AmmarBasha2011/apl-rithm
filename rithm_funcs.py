"""مولّد تلقائياً — مكتبة rithm لـ APL.

مكتبة rithm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rithm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RITHM_FUNCS = {
    "ريذم_فراكتيون_فراكتيون": "rithm.fraction.Fraction",
    "ريذم_فراكتيون_فراكتيون_راوند": "rithm.fraction.Fraction.round",
    "ريذم_ينتيجير_صحيح": "rithm.integer.Int",
    "ريذم_ينتيجير_صحيح_إلى_بايتات": "rithm.integer.Int.to_bytes",
    "ريذم_ينتيجير_صحيح_بيت_طول": "rithm.integer.Int.bit_length",
    "ريذم_ينتيجير_صحيح_جكد": "rithm.integer.Int.gcd",
    "ريذم_ينتيجير_صحيح_فروم_بايتات": "rithm.integer.Int.from_bytes",
    "ريذم_ينتيجير_صحيح_هل_بوير_من_تو": "rithm.integer.Int.is_power_of_two",
    "ريذم_ينومس_تي_بريكينج": "rithm.enums.TieBreaking",
    "ريذم_ينومس_ينديانيس": "rithm.enums.Endianness",
}

RITHM_CONSTS = {
    "ريذم_فراكتيون_TYPE_تشيكينج": "rithm.fraction.TYPE_CHECKING",
    "ريذم_ينتيجير_TYPE_تشيكينج": "rithm.integer.TYPE_CHECKING",
    "ريذم_ينومس_TYPE_تشيكينج": "rithm.enums.TYPE_CHECKING",
}

IMPORT_MODULES = ['rithm', 'rithm.enums', 'rithm.fraction', 'rithm.integer']
IMPORT_CHECK = r"(?<![\w.])(?:rithm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RITHM_HELP = [
    "# rithm - مكتبة rithm للغة APL",
]

_RITHM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rithm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RITHM_CONSTS:
        return RITHM_CONSTS[word]
    if word in RITHM_FUNCS:
        return RITHM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RITHM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RITHM_TOKEN.sub(_rithm_replace, text)
