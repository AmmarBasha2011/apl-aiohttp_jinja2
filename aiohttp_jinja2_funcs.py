"""مولّد تلقائياً — مكتبة aiohttp_jinja2 لـ APL.

مكتبة aiohttp_jinja2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiohttp_jinja2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOHTTP_JINJA2_FUNCS = {
    "يوهتب_جينجا_2_تيمبلات": "aiohttp_jinja2.template",
    "يوهتب_جينجا_2_جلب_ينف": "aiohttp_jinja2.get_env",
    "يوهتب_جينجا_2_ريكويست_بروسيسور": "aiohttp_jinja2.request_processor",
    "يوهتب_جينجا_2_ريندير_تيمبلات": "aiohttp_jinja2.render_template",
    "يوهتب_جينجا_2_ريندير_تيمبلات_اسينك": "aiohttp_jinja2.render_template_async",
    "يوهتب_جينجا_2_ريندير_نص": "aiohttp_jinja2.render_string",
    "يوهتب_جينجا_2_ريندير_نص_اسينك": "aiohttp_jinja2.render_string_async",
    "يوهتب_جينجا_2_سيتوب": "aiohttp_jinja2.setup",
    "يوهتب_جينجا_2_كونتيكست_بروسيسورس_ميدليوار": "aiohttp_jinja2.context_processors_middleware",
    "يوهتب_جينجا_2_هيلبيرس_ستاتيك_ورل": "aiohttp_jinja2.helpers.static_url",
    "يوهتب_جينجا_2_هيلبيرس_ورل_فور": "aiohttp_jinja2.helpers.url_for",
}

AIOHTTP_JINJA2_CONSTS = {
    "يوهتب_جينجا_2_ريكويست_كونتيكست_KEY": "aiohttp_jinja2.REQUEST_CONTEXT_KEY",
}

IMPORT_MODULES = ['aiohttp_jinja2', 'aiohttp_jinja2.helpers']
IMPORT_CHECK = r"(?<![\w.])(?:aiohttp_jinja2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOHTTP_JINJA2_HELP = [
    "# aiohttp_jinja2 - مكتبة aiohttp_jinja2 للغة APL",
]

_AIOHTTP_JINJA2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiohttp_jinja2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOHTTP_JINJA2_CONSTS:
        return AIOHTTP_JINJA2_CONSTS[word]
    if word in AIOHTTP_JINJA2_FUNCS:
        return AIOHTTP_JINJA2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOHTTP_JINJA2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOHTTP_JINJA2_TOKEN.sub(_aiohttp_jinja2_replace, text)
