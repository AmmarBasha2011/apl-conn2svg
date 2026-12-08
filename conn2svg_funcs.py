"""مولّد تلقائياً — مكتبة conn2svg لـ APL.

مكتبة conn2svg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية conn2svg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONN2SVG_FUNCS = {
    "كون_2_سفج_كون_2_سفج_بين": "conn2svg.conn2svg.Pin",
    "كون_2_سفج_كون_2_سفج_بين_باتيرن": "conn2svg.conn2svg.PinPattern",
    "كون_2_سفج_كون_2_سفج_بين_باتيرن_إلى_قاموس": "conn2svg.conn2svg.PinPattern.to_dict",
    "كون_2_سفج_كون_2_سفج_بين_باتيرن_ديسيجناتورس": "conn2svg.conn2svg.PinPattern.designators",
    "كون_2_سفج_كون_2_سفج_بين_سفج_يليمينتس": "conn2svg.conn2svg.Pin.svg_elements",
    "كون_2_سفج_كون_2_سفج_بين_نص": "conn2svg.conn2svg.PinText",
    "كون_2_سفج_كون_2_سفج_بين_نص_سفج_يليمينتس": "conn2svg.conn2svg.PinText.svg_elements",
    "كون_2_سفج_كون_2_سفج_بين_نص_ويدث": "conn2svg.conn2svg.PinText.width",
    "كون_2_سفج_كون_2_سفج_بيناوت_دراوينج": "conn2svg.conn2svg.PinoutDrawing",
    "كون_2_سفج_كون_2_سفج_بيناوت_دراوينج_إلى_سفج": "conn2svg.conn2svg.PinoutDrawing.to_svg",
    "كون_2_سفج_كون_2_سفج_بيناوت_دراوينج_حدّث_كولور": "conn2svg.conn2svg.PinoutDrawing.update_color",
    "كون_2_سفج_كون_2_سفج_بيناوت_دراوينج_حدّث_نيت": "conn2svg.conn2svg.PinoutDrawing.update_net",
    "كون_2_سفج_كون_2_سفج_بيناوت_دراوينج_حدّث_نيتس": "conn2svg.conn2svg.PinoutDrawing.update_nets",
    "كون_2_سفج_كون_2_سفج_بيناوت_دراوينج_سفج_دراوينج": "conn2svg.conn2svg.PinoutDrawing.svg_drawing",
}

CONN2SVG_CONSTS = {
    "كون_2_سفج_افتراضي_BG_COLOR": "conn2svg.DEFAULT_BG_COLOR",
    "كون_2_سفج_افتراضي_FONT_SIZE": "conn2svg.DEFAULT_FONT_SIZE",
    "كون_2_سفج_افتراضي_FONT_فاميلي": "conn2svg.DEFAULT_FONT_FAMILY",
    "كون_2_سفج_افتراضي_PIN_WIDTH": "conn2svg.DEFAULT_PIN_WIDTH",
    "كون_2_سفج_افتراضي_PIN_هيغت": "conn2svg.DEFAULT_PIN_HEIGHT",
    "كون_2_سفج_كون_2_سفج_افتراضي_BG_COLOR": "conn2svg.conn2svg.DEFAULT_BG_COLOR",
    "كون_2_سفج_كون_2_سفج_افتراضي_FONT_SIZE": "conn2svg.conn2svg.DEFAULT_FONT_SIZE",
    "كون_2_سفج_كون_2_سفج_افتراضي_FONT_فاميلي": "conn2svg.conn2svg.DEFAULT_FONT_FAMILY",
    "كون_2_سفج_كون_2_سفج_افتراضي_PIN_WIDTH": "conn2svg.conn2svg.DEFAULT_PIN_WIDTH",
    "كون_2_سفج_كون_2_سفج_افتراضي_PIN_هيغت": "conn2svg.conn2svg.DEFAULT_PIN_HEIGHT",
}

IMPORT_MODULES = ['conn2svg', 'conn2svg.conn2svg']
IMPORT_CHECK = r"(?<![\w.])(?:conn2svg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONN2SVG_HELP = [
    "# conn2svg - مكتبة conn2svg للغة APL",
]

_CONN2SVG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _conn2svg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONN2SVG_CONSTS:
        return CONN2SVG_CONSTS[word]
    if word in CONN2SVG_FUNCS:
        return CONN2SVG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONN2SVG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONN2SVG_TOKEN.sub(_conn2svg_replace, text)
