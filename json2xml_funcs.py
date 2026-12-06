"""مولّد تلقائياً — مكتبة json2xml لـ APL.

مكتبة json2xml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json2xml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON2XML_FUNCS = {
    "جسون_2_كسمل_باكيند_سيليكتور_باكيند_ادابتير": "json2xml.backend_selector.BackendAdapter",
    "جسون_2_كسمل_باكيند_سيليكتور_باكيند_ادابتير_ريندير": "json2xml.backend_selector.BackendAdapter.render",
    "جسون_2_كسمل_باكيند_سيليكتور_باكيند_ادابتير_كان_هاندل": "json2xml.backend_selector.BackendAdapter.can_handle",
    "جسون_2_كسمل_باكيند_سيليكتور_باكيند_سيليكتور": "json2xml.backend_selector.BackendSelector",
    "جسون_2_كسمل_باكيند_سيليكتور_باكيند_سيليكتور_ريندير": "json2xml.backend_selector.BackendSelector.render",
    "جسون_2_كسمل_باكيند_سيليكتور_روست_رينديرس_روت_يدينتيكالي": "json2xml.backend_selector.rust_renders_root_identically",
    "جسون_2_كسمل_باكيند_سيليكتور_روست_رينديرس_يدينتيكالي": "json2xml.backend_selector.rust_renders_identically",
    "جسون_2_كسمل_جسون_2_كسمل_جسون_2_كسمل": "json2xml.json2xml.Json2xml",
    "جسون_2_كسمل_جسون_2_كسمل_جسون_2_كسمل_إلى_كسمل": "json2xml.json2xml.Json2xml.to_xml",
    "جسون_2_كسمل_ديكتوكسمل_افتراضي_عنصر_فونك": "json2xml.dicttoxml.default_item_func",
    "جسون_2_كسمل_ديكتوكسمل_جلب_فريد_يد": "json2xml.dicttoxml.get_unique_id",
    "جسون_2_كسمل_ديكتوكسمل_جلب_كسباث_31_تاج_اسم": "json2xml.dicttoxml.get_xpath31_tag_name",
    "جسون_2_كسمل_ديكتوكسمل_جلب_كسمل_نوع": "json2xml.dicttoxml.get_xml_type",
    "جسون_2_كسمل_ديكتوكسمل_ديكتوكسمل": "json2xml.dicttoxml.dicttoxml",
    "جسون_2_كسمل_ديكتوكسمل_سيرياليز": "json2xml.dicttoxml.serialize",
    "جسون_2_كسمل_ديكتوكسمل_سيرياليزير_إعداد": "json2xml.dicttoxml.SerializerConfig",
    "جسون_2_كسمل_ديكتوكسمل_فاست_تشيك_كونفيرسيون_بودجيت": "json2xml.dicttoxml_fast.check_conversion_budget",
    "جسون_2_كسمل_ديكتوكسمل_فاست_جلب_باكيند": "json2xml.dicttoxml_fast.get_backend",
    "جسون_2_كسمل_ديكتوكسمل_فاست_ديكتوكسمل": "json2xml.dicttoxml_fast.dicttoxml",
    "جسون_2_كسمل_ديكتوكسمل_فاست_هل_روست_افيلابل": "json2xml.dicttoxml_fast.is_rust_available",
    "جسون_2_كسمل_ديكتوكسمل_فاست_وراب_كداتا": "json2xml.dicttoxml_fast.wrap_cdata",
    "جسون_2_كسمل_ديكتوكسمل_فاست_يسكاب_كسمل": "json2xml.dicttoxml_fast.escape_xml",
    "جسون_2_كسمل_ديكتوكسمل_فاليدات_كسمل_اتر_ناميس": "json2xml.dicttoxml.validate_xml_attr_names",
    "جسون_2_كسمل_ديكتوكسمل_قائمة_2_كسمل_نص": "json2xml.dicttoxml.list2xml_str",
    "جسون_2_كسمل_ديكتوكسمل_قاموس_2_كسمل_نص": "json2xml.dicttoxml.dict2xml_str",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت": "json2xml.dicttoxml.convert",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت_إلى_كسباث_31": "json2xml.dicttoxml.convert_to_xpath31",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت_قائمة": "json2xml.dicttoxml.convert_list",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت_قاموس": "json2xml.dicttoxml.convert_dict",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت_كف": "json2xml.dicttoxml.convert_kv",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت_كف_فاليد_اسم": "json2xml.dicttoxml.convert_kv_valid_name",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت_لاشيء": "json2xml.dicttoxml.convert_none",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت_لاشيء_فاليد_اسم": "json2xml.dicttoxml.convert_none_valid_name",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت_منطقي": "json2xml.dicttoxml.convert_bool",
    "جسون_2_كسمل_ديكتوكسمل_كونفيرت_منطقي_فاليد_اسم": "json2xml.dicttoxml.convert_bool_valid_name",
    "جسون_2_كسمل_ديكتوكسمل_ماك_اترسترينج": "json2xml.dicttoxml.make_attrstring",
    "جسون_2_كسمل_ديكتوكسمل_ماك_تيبيد_اترسترينج": "json2xml.dicttoxml.make_typed_attrstring",
    "جسون_2_كسمل_ديكتوكسمل_ماك_فاليد_كسمل_اسم": "json2xml.dicttoxml.make_valid_xml_name",
    "جسون_2_كسمل_ديكتوكسمل_ماك_يد": "json2xml.dicttoxml.make_id",
    "جسون_2_كسمل_ديكتوكسمل_هل_بريميتيف_نوع": "json2xml.dicttoxml.is_primitive_type",
    "جسون_2_كسمل_ديكتوكسمل_وراب_كداتا": "json2xml.dicttoxml.wrap_cdata",
    "جسون_2_كسمل_ديكتوكسمل_يسكاب_كسمل": "json2xml.dicttoxml.escape_xml",
    "جسون_2_كسمل_كلي_CLI_ابليكاتيون": "json2xml.cli.CLIApplication",
    "جسون_2_كسمل_كلي_CLI_ابليكاتيون_اقرأ_فروم_ستدين": "json2xml.cli.CLIApplication.read_from_stdin",
    "جسون_2_كسمل_كلي_CLI_ابليكاتيون_اقرأ_ينبوت": "json2xml.cli.CLIApplication.read_input",
    "جسون_2_كسمل_كلي_CLI_ابليكاتيون_اكتب_اوتبوت": "json2xml.cli.CLIApplication.write_output",
    "جسون_2_كسمل_كلي_CLI_ابليكاتيون_كونفيرت": "json2xml.cli.CLIApplication.convert",
    "جسون_2_كسمل_كلي_CLI_كونفيرسيون_خيارات": "json2xml.cli.CLIConversionOptions",
    "جسون_2_كسمل_كلي_CLI_كونفيرسيون_خيارات_فروم_ناميسباك": "json2xml.cli.CLIConversionOptions.from_namespace",
    "جسون_2_كسمل_كلي_إنشاء_بارسير": "json2xml.cli.create_parser",
    "جسون_2_كسمل_كلي_اقرأ_فروم_ستدين": "json2xml.cli.read_from_stdin",
    "جسون_2_كسمل_كلي_اقرأ_ينبوت": "json2xml.cli.read_input",
    "جسون_2_كسمل_كلي_اكتب_اوتبوت": "json2xml.cli.write_output",
    "جسون_2_كسمل_كلي_مين": "json2xml.cli.main",
    "جسون_2_كسمل_كلي_يكسيت_ويث_خطأ": "json2xml.cli.exit_with_error",
    "جسون_2_كسمل_وتيلس_JSON_اقرأ_خطأ": "json2xml.utils.JSONReadError",
    "جسون_2_كسمل_وتيلس_URL_اقرأ_خطأ": "json2xml.utils.URLReadError",
    "جسون_2_كسمل_وتيلس_ريدفرومجسون": "json2xml.utils.readfromjson",
    "جسون_2_كسمل_وتيلس_ريدفرومسترينج": "json2xml.utils.readfromstring",
    "جسون_2_كسمل_وتيلس_ريدفرومورل": "json2xml.utils.readfromurl",
    "جسون_2_كسمل_وتيلس_نص_اقرأ_خطأ": "json2xml.utils.StringReadError",
    "جسون_2_كسمل_وتيلس_ينفاليد_بيانات_خطأ": "json2xml.utils.InvalidDataError",
}

JSON2XML_CONSTS = {
    "جسون_2_كسمل_جسون_2_كسمل_افتراضي_MAX_DEPTH": "json2xml.json2xml.DEFAULT_MAX_DEPTH",
    "جسون_2_كسمل_جسون_2_كسمل_افتراضي_MAX_ITEMS": "json2xml.json2xml.DEFAULT_MAX_ITEMS",
    "جسون_2_كسمل_جسون_2_كسمل_افتراضي_MAX_اوتبوت_BYTES": "json2xml.json2xml.DEFAULT_MAX_OUTPUT_BYTES",
    "جسون_2_كسمل_جسون_2_كسمل_بريتي_يندينت": "json2xml.json2xml.PRETTY_INDENT",
    "جسون_2_كسمل_ديكتوكسمل_XPATH_فونكتيونس_NS": "json2xml.dicttoxml.XPATH_FUNCTIONS_NS",
    "جسون_2_كسمل_كلي_EMAIL": "json2xml.cli.EMAIL",
    "جسون_2_كسمل_كلي_اوثور": "json2xml.cli.AUTHOR",
    "جسون_2_كسمل_وتيلس_افتراضي_MAX_ريسبونس_BYTES": "json2xml.utils.DEFAULT_MAX_RESPONSE_BYTES",
    "جسون_2_كسمل_وتيلس_كومبريسيد_READ_CHUNK_BYTES": "json2xml.utils.COMPRESSED_READ_CHUNK_BYTES",
}

IMPORT_MODULES = ['json2xml', 'json2xml.backend_selector', 'json2xml.cli', 'json2xml.dicttoxml', 'json2xml.dicttoxml_fast', 'json2xml.json2xml', 'json2xml.utils']
IMPORT_CHECK = r"(?<![\w.])(?:json2xml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON2XML_HELP = [
    "# json2xml - مكتبة json2xml للغة APL",
]

_JSON2XML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json2xml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON2XML_CONSTS:
        return JSON2XML_CONSTS[word]
    if word in JSON2XML_FUNCS:
        return JSON2XML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON2XML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON2XML_TOKEN.sub(_json2xml_replace, text)
