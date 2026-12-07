"""مولّد تلقائياً — مكتبة distinctipy لـ APL.

مكتبة distinctipy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية distinctipy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISTINCTIPY_FUNCS = {
    "ديستينكتيبي_ديستينكتيبي_جلب_رجب_256": "distinctipy.distinctipy.get_rgb256",
    "ديستينكتيبي_ديستينكتيبي_جلب_عشوائي_كولور": "distinctipy.distinctipy.get_random_color",
    "ديستينكتيبي_ديستينكتيبي_جلب_كولورس": "distinctipy.distinctipy.get_colors",
    "ديستينكتيبي_ديستينكتيبي_جلب_كولورماب": "distinctipy.distinctipy.get_colormap",
    "ديستينكتيبي_ديستينكتيبي_جلب_نص_كولور": "distinctipy.distinctipy.get_text_color",
    "ديستينكتيبي_ديستينكتيبي_جلب_هيكس": "distinctipy.distinctipy.get_hex",
    "ديستينكتيبي_ديستينكتيبي_كولور_ديستانك": "distinctipy.distinctipy.color_distance",
    "ديستينكتيبي_ديستينكتيبي_كولور_سواتش": "distinctipy.distinctipy.color_swatch",
    "ديستينكتيبي_ديستينكتيبي_مميز_كولور": "distinctipy.distinctipy.distinct_color",
    "ديستينكتيبي_ديستينكتيبي_ينفيرت_كولورس": "distinctipy.distinctipy.invert_colors",
    "ديستينكتيبي_كولوربليند_انوميليز": "distinctipy.colorblind.anomylize",
    "ديستينكتيبي_كولوربليند_بليند_MK": "distinctipy.colorblind.blindMK",
    "ديستينكتيبي_كولوربليند_رجب_2_كسيز": "distinctipy.colorblind.rgb2xyz",
    "ديستينكتيبي_كولوربليند_سيمولات_كلوستيرس": "distinctipy.colorblind.simulate_clusters",
    "ديستينكتيبي_كولوربليند_سيمولات_كولورس": "distinctipy.colorblind.simulate_colors",
    "ديستينكتيبي_كولوربليند_سيمولات_يماج": "distinctipy.colorblind.simulate_image",
    "ديستينكتيبي_كولوربليند_كسيز_2_رجب": "distinctipy.colorblind.xyz2rgb",
    "ديستينكتيبي_كولوربليند_كولوربليند_صفّي": "distinctipy.colorblind.colorblind_filter",
    "ديستينكتيبي_كولوربليند_مونوتشروم": "distinctipy.colorblind.monochrome",
    "ديستينكتيبي_كولورسيتس_جلب_كولورس": "distinctipy.colorsets.get_colors",
    "ديستينكتيبي_كولورسيتس_جلب_كولورماب": "distinctipy.colorsets.get_colormap",
    "ديستينكتيبي_كولورسيتس_ضبط_باليت": "distinctipy.colorsets.set_palette",
    "ديستينكتيبي_كولورسيتس_قائمة_كولورسيتس": "distinctipy.colorsets.list_colorsets",
    "ديستينكتيبي_يكسامبليس_كومبار_كلوستيرس": "distinctipy.examples.compare_clusters",
    "ديستينكتيبي_يكسامبليس_كومبار_كولورس": "distinctipy.examples.compare_colors",
}

DISTINCTIPY_CONSTS = {
}

IMPORT_MODULES = ['distinctipy', 'distinctipy.colorblind', 'distinctipy.colorsets', 'distinctipy.distinctipy', 'distinctipy.examples']
IMPORT_CHECK = r"(?<![\w.])(?:distinctipy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISTINCTIPY_HELP = [
    "# distinctipy - مكتبة distinctipy للغة APL",
]

_DISTINCTIPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _distinctipy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISTINCTIPY_CONSTS:
        return DISTINCTIPY_CONSTS[word]
    if word in DISTINCTIPY_FUNCS:
        return DISTINCTIPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISTINCTIPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISTINCTIPY_TOKEN.sub(_distinctipy_replace, text)
