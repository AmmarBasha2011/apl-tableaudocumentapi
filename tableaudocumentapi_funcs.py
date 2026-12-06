"""مولّد تلقائياً — مكتبة tableaudocumentapi لـ APL.

مكتبة tableaudocumentapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tableaudocumentapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TABLEAUDOCUMENTAPI_FUNCS = {
    "تابليودوكومينتابي_بروبيرتي_ديكوراتورس_ارجومينت_هل_واحد_من": "tableaudocumentapi.property_decorators.argument_is_one_of",
    "تابليودوكومينتابي_داتاساورك_أساس_36_ينكود": "tableaudocumentapi.datasource.base36encode",
    "تابليودوكومينتابي_داتاساورك_داتاساورك": "tableaudocumentapi.datasource.Datasource",
    "تابليودوكومينتابي_داتاساورك_داتاساورك_أضف_فيلد": "tableaudocumentapi.datasource.Datasource.add_field",
    "تابليودوكومينتابي_داتاساورك_داتاساورك_أضف_كالكولاتيون": "tableaudocumentapi.datasource.Datasource.add_calculation",
    "تابليودوكومينتابي_داتاساورك_داتاساورك_احذف_فيلد": "tableaudocumentapi.datasource.Datasource.remove_field",
    "تابليودوكومينتابي_داتاساورك_داتاساورك_امسح_ريبوسيتوري_لوكاتيون": "tableaudocumentapi.datasource.Datasource.clear_repository_location",
    "تابليودوكومينتابي_داتاساورك_داتاساورك_ساف": "tableaudocumentapi.datasource.Datasource.save",
    "تابليودوكومينتابي_داتاساورك_داتاساورك_ساف_اس": "tableaudocumentapi.datasource.Datasource.save_as",
    "تابليودوكومينتابي_داتاساورك_داتاساورك_فروم_كونيكتيونس": "tableaudocumentapi.datasource.Datasource.from_connections",
    "تابليودوكومينتابي_داتاساورك_داتاساورك_فروم_ملف": "tableaudocumentapi.datasource.Datasource.from_file",
    "تابليودوكومينتابي_داتاساورك_فيلد_ديكتيوناري": "tableaudocumentapi.datasource.FieldDictionary",
    "تابليودوكومينتابي_داتاساورك_فيلد_ديكتيوناري_وسيد_حسب_شيت": "tableaudocumentapi.datasource.FieldDictionary.used_by_sheet",
    "تابليودوكومينتابي_داتاساورك_كونيكتيون_بارسير": "tableaudocumentapi.datasource.ConnectionParser",
    "تابليودوكومينتابي_داتاساورك_كونيكتيون_بارسير_جلب_كونيكتيونس": "tableaudocumentapi.datasource.ConnectionParser.get_connections",
    "تابليودوكومينتابي_دبكلاس_هل_فاليد_دبكلاس": "tableaudocumentapi.dbclass.is_valid_dbclass",
    "تابليودوكومينتابي_فيلد_فيلد": "tableaudocumentapi.field.Field",
    "تابليودوكومينتابي_فيلد_فيلد_أضف_الياس": "tableaudocumentapi.field.Field.add_alias",
    "تابليودوكومينتابي_فيلد_فيلد_أضف_وسيد_ين": "tableaudocumentapi.field.Field.add_used_in",
    "تابليودوكومينتابي_فيلد_فيلد_إنشاء_فيلد_كسمل": "tableaudocumentapi.field.Field.create_field_xml",
    "تابليودوكومينتابي_فيلد_فيلد_ابلي_ميتاداتا": "tableaudocumentapi.field.Field.apply_metadata",
    "تابليودوكومينتابي_فيلد_فيلد_بريتي_كسمل": "tableaudocumentapi.field.Field.pretty_xml",
    "تابليودوكومينتابي_فيلد_فيلد_ديتيليد_نص": "tableaudocumentapi.field.Field.detailed_str",
    "تابليودوكومينتابي_فيلد_فيلد_فروم_كولومن_كسمل": "tableaudocumentapi.field.Field.from_column_xml",
    "تابليودوكومينتابي_فيلد_فيلد_فروم_ميتاداتا_كسمل": "tableaudocumentapi.field.Field.from_metadata_xml",
    "تابليودوكومينتابي_كسفيل_بويلد_ارتشيف_ملف": "tableaudocumentapi.xfile.build_archive_file",
    "تابليودوكومينتابي_كسفيل_تابليو_فيرسيون_نوت_سوبورتيد_استثناء": "tableaudocumentapi.xfile.TableauVersionNotSupportedException",
    "تابليودوكومينتابي_كسفيل_تابليو_ينفاليد_ملف_استثناء": "tableaudocumentapi.xfile.TableauInvalidFileException",
    "تابليودوكومينتابي_كسفيل_تيمبوراري_ديريكتوري": "tableaudocumentapi.xfile.temporary_directory",
    "تابليودوكومينتابي_كسفيل_جد_ملف_ين_اضمم": "tableaudocumentapi.xfile.find_file_in_zip",
    "تابليودوكومينتابي_كسفيل_جلب_كسمل_فروم_ارتشيف": "tableaudocumentapi.xfile.get_xml_from_archive",
    "تابليودوكومينتابي_كسفيل_ساف_ينتو_ارتشيف": "tableaudocumentapi.xfile.save_into_archive",
    "تابليودوكومينتابي_كسفيل_كسمل_افتح": "tableaudocumentapi.xfile.xml_open",
    "تابليودوكومينتابي_كونيكتيون_كونيكتيون": "tableaudocumentapi.connection.Connection",
    "تابليودوكومينتابي_كونيكتيون_كونيكتيون_فروم_اتريبوتيس": "tableaudocumentapi.connection.Connection.from_attributes",
    "تابليودوكومينتابي_مولتيلوكوب_قاموس_مولتي_لوكوب_قاموس": "tableaudocumentapi.multilookup_dict.MultiLookupDict",
    "تابليودوكومينتابي_مولتيلوكوب_قاموس_مولتي_لوكوب_قاموس_جلب": "tableaudocumentapi.multilookup_dict.MultiLookupDict.get",
    "تابليودوكومينتابي_وركبوك_وركبوك": "tableaudocumentapi.workbook.Workbook",
    "تابليودوكومينتابي_وركبوك_وركبوك_ساف": "tableaudocumentapi.workbook.Workbook.save",
    "تابليودوكومينتابي_وركبوك_وركبوك_ساف_اس": "tableaudocumentapi.workbook.Workbook.save_as",
}

TABLEAUDOCUMENTAPI_CONSTS = {
}

IMPORT_MODULES = ['tableaudocumentapi', 'tableaudocumentapi.connection', 'tableaudocumentapi.datasource', 'tableaudocumentapi.dbclass', 'tableaudocumentapi.field', 'tableaudocumentapi.multilookup_dict', 'tableaudocumentapi.property_decorators', 'tableaudocumentapi.workbook', 'tableaudocumentapi.xfile']
IMPORT_CHECK = r"(?<![\w.])(?:tableaudocumentapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TABLEAUDOCUMENTAPI_HELP = [
    "# tableaudocumentapi - مكتبة tableaudocumentapi للغة APL",
]

_TABLEAUDOCUMENTAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tableaudocumentapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TABLEAUDOCUMENTAPI_CONSTS:
        return TABLEAUDOCUMENTAPI_CONSTS[word]
    if word in TABLEAUDOCUMENTAPI_FUNCS:
        return TABLEAUDOCUMENTAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TABLEAUDOCUMENTAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TABLEAUDOCUMENTAPI_TOKEN.sub(_tableaudocumentapi_replace, text)
