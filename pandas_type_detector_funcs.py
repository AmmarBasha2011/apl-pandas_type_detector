"""مولّد تلقائياً — مكتبة pandas_type_detector لـ APL.

مكتبة pandas_type_detector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pandas_type_detector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANDAS_TYPE_DETECTOR_FUNCS = {
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_بولين_ديتيكتور": "pandas_type_detector.type_detector.BooleanDetector",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_بولين_ديتيكتور_ديتيكت": "pandas_type_detector.type_detector.BooleanDetector.detect",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_بولين_ديتيكتور_كونفيرت": "pandas_type_detector.type_detector.BooleanDetector.convert",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_بيانات_نوع": "pandas_type_detector.type_detector.DataType",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_تاريخ_وقت_ديتيكتور": "pandas_type_detector.type_detector.DateTimeDetector",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_تاريخ_وقت_ديتيكتور_ديتيكت": "pandas_type_detector.type_detector.DateTimeDetector.detect",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_تاريخ_وقت_ديتيكتور_كونفيرت": "pandas_type_detector.type_detector.DateTimeDetector.convert",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_ديتيكتيون_نتيجة": "pandas_type_detector.type_detector.DetectionResult",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_لغة_إعداد": "pandas_type_detector.type_detector.LocaleConfig",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نص_ديتيكتور": "pandas_type_detector.type_detector.TextDetector",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نص_ديتيكتور_ديتيكت": "pandas_type_detector.type_detector.TextDetector.detect",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نص_ديتيكتور_كونفيرت": "pandas_type_detector.type_detector.TextDetector.convert",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نوع_ديتيكتور": "pandas_type_detector.type_detector.TypeDetector",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نوع_ديتيكتور_ديتيكت": "pandas_type_detector.type_detector.TypeDetector.detect",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نوع_ديتيكتور_كونفيرت": "pandas_type_detector.type_detector.TypeDetector.convert",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نوع_ديتيكتيون_بيبيلين": "pandas_type_detector.type_detector.TypeDetectionPipeline",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نوع_ديتيكتيون_بيبيلين_ديتيكت_كولومن_نوع": "pandas_type_detector.type_detector.TypeDetectionPipeline.detect_column_type",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نوع_ديتيكتيون_بيبيلين_فيكس_داتافرام_دتيبيس": "pandas_type_detector.type_detector.TypeDetectionPipeline.fix_dataframe_dtypes",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نوميريك_ديتيكتور": "pandas_type_detector.type_detector.NumericDetector",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نوميريك_ديتيكتور_ديتيكت": "pandas_type_detector.type_detector.NumericDetector.detect",
    "بانداس_نوع_ديتيكتور_نوع_ديتيكتور_نوميريك_ديتيكتور_كونفيرت": "pandas_type_detector.type_detector.NumericDetector.convert",
}

PANDAS_TYPE_DETECTOR_CONSTS = {
}

IMPORT_MODULES = ['pandas_type_detector', 'pandas_type_detector.type_detector']
IMPORT_CHECK = r"(?<![\w.])(?:pandas_type_detector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANDAS_TYPE_DETECTOR_HELP = [
    "# pandas_type_detector - مكتبة pandas_type_detector للغة APL",
]

_PANDAS_TYPE_DETECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pandas_type_detector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANDAS_TYPE_DETECTOR_CONSTS:
        return PANDAS_TYPE_DETECTOR_CONSTS[word]
    if word in PANDAS_TYPE_DETECTOR_FUNCS:
        return PANDAS_TYPE_DETECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANDAS_TYPE_DETECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANDAS_TYPE_DETECTOR_TOKEN.sub(_pandas_type_detector_replace, text)
