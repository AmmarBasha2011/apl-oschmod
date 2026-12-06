"""مولّد تلقائياً — مكتبة oschmod لـ APL.

مكتبة oschmod للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oschmod، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSCHMOD_FUNCS = {
    "وستشمود_افتح_جديد": "oschmod.open_new",
    "وستشمود_انسخ_نمط": "oschmod.copy_mode",
    "وستشمود_برينت_نمط_بيرميسيونس": "oschmod.print_mode_permissions",
    "وستشمود_برينت_وبج_معلومات": "oschmod.print_obj_info",
    "وستشمود_برينت_وين_اك_نوع": "oschmod.print_win_ace_type",
    "وستشمود_برينت_وين_بيرميسيونس": "oschmod.print_win_permissions",
    "وستشمود_برينت_وين_ينهيريتانك": "oschmod.print_win_inheritance",
    "وستشمود_بيرم_تيست": "oschmod.perm_test",
    "وستشمود_جلب_جمّع": "oschmod.get_group",
    "وستشمود_جلب_فول_نمط": "oschmod.get_full_mode",
    "وستشمود_جلب_نمط": "oschmod.get_mode",
    "وستشمود_جلب_وبجيكت_نوع": "oschmod.get_object_type",
    "وستشمود_جلب_ونير": "oschmod.get_owner",
    "وستشمود_جلب_يفيكتيف_نمط": "oschmod.get_effective_mode",
    "وستشمود_سيد_كونفليكت_خطأ": "oschmod.SidConflictError",
    "وستشمود_ضبط_نمط": "oschmod.set_mode",
    "وستشمود_ضبط_نمط_ريكورسيف": "oschmod.set_mode_recursive",
    "وستشمود_كلي_مين": "oschmod.cli.main",
    "وستشمود_كونفيرت_حالة_إلى_وين": "oschmod.convert_stat_to_win",
    "وستشمود_كونفيرت_وين_إلى_حالة": "oschmod.convert_win_to_stat",
    "وستشمود_مكدير": "oschmod.mkdir",
    "وستشمود_نمط_إلى_سيمبوليك": "oschmod.mode_to_symbolic",
    "وستشمود_نمط_خطأ": "oschmod.ModeError",
    "وستشمود_وين_جلب_بيرميسيونس": "oschmod.win_get_permissions",
    "وستشمود_وين_جلب_جمّع_سيد": "oschmod.win_get_group_sid",
    "وستشمود_وين_جلب_وبجيكت_سيدس": "oschmod.win_get_object_sids",
    "وستشمود_وين_جلب_وثير_سيد": "oschmod.win_get_other_sid",
    "وستشمود_وين_جلب_وسير_نوع": "oschmod.win_get_user_type",
    "وستشمود_وين_جلب_ونير_سيد": "oschmod.win_get_owner_sid",
    "وستشمود_وين_ضبط_بيرميسيونس": "oschmod.win_set_permissions",
}

OSCHMOD_CONSTS = {
    "وستشمود_FILE": "oschmod.FILE",
    "وستشمود_GROUP": "oschmod.GROUP",
    "وستشمود_HAS_PWD": "oschmod.HAS_PWD",
    "وستشمود_HAS_بيوين32": "oschmod.HAS_PYWIN32",
    "وستشمود_IS_نوافذ": "oschmod.IS_WINDOWS",
    "وستشمود_OTHER": "oschmod.OTHER",
    "وستشمود_OWNER": "oschmod.OWNER",
    "وستشمود_READ": "oschmod.READ",
    "وستشمود_USERS_SID": "oschmod.USERS_SID",
    "وستشمود_WRITE": "oschmod.WRITE",
    "وستشمود_اوثينتيكاتيد_USERS_SID": "oschmod.AUTHENTICATED_USERS_SID",
    "وستشمود_ديريكتوري": "oschmod.DIRECTORY",
    "وستشمود_سيستيم_SID": "oschmod.SYSTEM_SID",
    "وستشمود_يفيريون_SID": "oschmod.EVERYONE_SID",
    "وستشمود_يكسيكوت": "oschmod.EXECUTE",
}

IMPORT_MODULES = ['oschmod', 'oschmod.cli']
IMPORT_CHECK = r"(?<![\w.])(?:oschmod)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSCHMOD_HELP = [
    "# oschmod - مكتبة oschmod للغة APL",
]

_OSCHMOD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oschmod_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSCHMOD_CONSTS:
        return OSCHMOD_CONSTS[word]
    if word in OSCHMOD_FUNCS:
        return OSCHMOD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSCHMOD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSCHMOD_TOKEN.sub(_oschmod_replace, text)
