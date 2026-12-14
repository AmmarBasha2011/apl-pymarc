"""مولّد تلقائياً — مكتبة pymarc لـ APL.

مكتبة pymarc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymarc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMARC_FUNCS = {
    "بيمارك_ريدير_JSON_ريدير": "pymarc.reader.JSONReader",
    "بيمارك_ريدير_MARC_ريدير": "pymarc.reader.MARCReader",
    "بيمارك_ريدير_MARC_ريدير_أغلق": "pymarc.reader.MARCReader.close",
    "بيمارك_ريدير_MARC_ماكير_ريدير": "pymarc.reader.MARCMakerReader",
    "بيمارك_ريدير_ريدير": "pymarc.reader.Reader",
    "بيمارك_ريدير_طبّق_ريكوردس": "pymarc.reader.map_records",
    "بيمارك_ريكورد_ريكورد": "pymarc.record.Record",
    "بيمارك_ريكورد_ريكورد_أضف_فيلد": "pymarc.record.Record.add_field",
    "بيمارك_ريكورد_ريكورد_أضف_مجمّع_فيلد": "pymarc.record.Record.add_grouped_field",
    "بيمارك_ريكورد_ريكورد_أضف_ورديريد_فيلد": "pymarc.record.Record.add_ordered_field",
    "بيمارك_ريكورد_ريكورد_احذف_فيلد": "pymarc.record.Record.remove_field",
    "بيمارك_ريكورد_ريكورد_احذف_فيلدس": "pymarc.record.Record.remove_fields",
    "بيمارك_ريكورد_ريكورد_اس_جسون": "pymarc.record.Record.as_json",
    "بيمارك_ريكورد_ريكورد_اس_قاموس": "pymarc.record.Record.as_dict",
    "بيمارك_ريكورد_ريكورد_اس_مارك": "pymarc.record.Record.as_marc",
    "بيمارك_ريكورد_ريكورد_اس_مارك_21": "pymarc.record.Record.as_marc21",
    "بيمارك_ريكورد_ريكورد_جلب": "pymarc.record.Record.get",
    "بيمارك_ريكورد_ريكورد_جلب_فيلدس": "pymarc.record.Record.get_fields",
    "بيمارك_ريكورد_ريكورد_جلب_لينكيد_فيلدس": "pymarc.record.Record.get_linked_fields",
    "بيمارك_ريكورد_ريكورد_ديكود_مارك": "pymarc.record.Record.decode_marc",
    "بيمارك_ريكورد_طبّق_مارك_8_ريكورد": "pymarc.record.map_marc8_record",
    "بيمارك_ريكورد_نورماليز_سوبفيلد_كود": "pymarc.record.normalize_subfield_code",
    "بيمارك_فيلد_راو_فيلد": "pymarc.field.RawField",
    "بيمارك_فيلد_راو_فيلد_اس_مارك": "pymarc.field.RawField.as_marc",
    "بيمارك_فيلد_سوبفيلد": "pymarc.field.Subfield",
    "بيمارك_فيلد_طبّق_مارك_8_فيلد": "pymarc.field.map_marc8_field",
    "بيمارك_فيلد_فيلد": "pymarc.field.Field",
    "بيمارك_فيلد_فيلد_أضف_سوبفيلد": "pymarc.field.Field.add_subfield",
    "بيمارك_فيلد_فيلد_احذف_سوبفيلد": "pymarc.field.Field.delete_subfield",
    "بيمارك_فيلد_فيلد_اس_مارك": "pymarc.field.Field.as_marc",
    "بيمارك_فيلد_فيلد_اس_مارك_21": "pymarc.field.Field.as_marc21",
    "بيمارك_فيلد_فيلد_جلب": "pymarc.field.Field.get",
    "بيمارك_فيلد_فيلد_جلب_سوبفيلدس": "pymarc.field.Field.get_subfields",
    "بيمارك_فيلد_فيلد_سوبفيلدس_اس_قاموس": "pymarc.field.Field.subfields_as_dict",
    "بيمارك_فيلد_فيلد_فورمات_فيلد": "pymarc.field.Field.format_field",
    "بيمارك_فيلد_فيلد_قيمة": "pymarc.field.Field.value",
    "بيمارك_فيلد_فيلد_كونفيرت_ليجاسي_سوبفيلدس": "pymarc.field.Field.convert_legacy_subfields",
    "بيمارك_فيلد_فيلد_لينكاج_وكورينك_نوم": "pymarc.field.Field.linkage_occurrence_num",
    "بيمارك_فيلد_فيلد_هل_سوبجيكت_فيلد": "pymarc.field.Field.is_subject_field",
    "بيمارك_فيلد_فيلد_هل_كونترول_فيلد": "pymarc.field.Field.is_control_field",
    "بيمارك_فيلد_ينديكاتورس": "pymarc.field.Indicators",
    "بيمارك_ليدير_ليدير": "pymarc.leader.Leader",
    "بيمارك_مارك_8_MARC_8_إلى_ونيكود": "pymarc.marc8.MARC8ToUnicode",
    "بيمارك_مارك_8_MARC_8_إلى_ونيكود_ترانسلات": "pymarc.marc8.MARC8ToUnicode.translate",
    "بيمارك_مارك_8_مارك_8_إلى_ونيكود": "pymarc.marc8.marc8_to_unicode",
    "بيمارك_ماركجسون_JSON_هاندلير": "pymarc.marcjson.JSONHandler",
    "بيمارك_ماركجسون_JSON_هاندلير_بروسيس_ريكورد": "pymarc.marcjson.JSONHandler.process_record",
    "بيمارك_ماركجسون_JSON_هاندلير_يليمينت": "pymarc.marcjson.JSONHandler.element",
    "بيمارك_ماركجسون_JSON_هاندلير_يليمينتس": "pymarc.marcjson.JSONHandler.elements",
    "بيمارك_ماركجسون_بارس_جسون_إلى_اري": "pymarc.marcjson.parse_json_to_array",
    "بيمارك_ماركسمل_بارس_كسمل": "pymarc.marcxml.parse_xml",
    "بيمارك_ماركسمل_بارس_كسمل_إلى_اري": "pymarc.marcxml.parse_xml_to_array",
    "بيمارك_ماركسمل_ريكورد_إلى_كسمل": "pymarc.marcxml.record_to_xml",
    "بيمارك_ماركسمل_ريكورد_إلى_كسمل_نود": "pymarc.marcxml.record_to_xml_node",
    "بيمارك_ماركسمل_طبّق_كسمل": "pymarc.marcxml.map_xml",
    "بيمارك_ماركسمل_كسمل_هاندلير": "pymarc.marcxml.XmlHandler",
    "بيمارك_ماركسمل_كسمل_هاندلير_بدء_يليمينت_NS": "pymarc.marcxml.XmlHandler.startElementNS",
    "بيمارك_ماركسمل_كسمل_هاندلير_بروسيس_ريكورد": "pymarc.marcxml.XmlHandler.process_record",
    "بيمارك_ماركسمل_كسمل_هاندلير_تشاراكتيرس": "pymarc.marcxml.XmlHandler.characters",
    "بيمارك_ماركسمل_كسمل_هاندلير_نهاية_يليمينت_NS": "pymarc.marcxml.XmlHandler.endElementNS",
    "بيمارك_وريتير_JSON_وريتير": "pymarc.writer.JSONWriter",
    "بيمارك_وريتير_JSON_وريتير_أغلق": "pymarc.writer.JSONWriter.close",
    "بيمارك_وريتير_JSON_وريتير_اكتب": "pymarc.writer.JSONWriter.write",
    "بيمارك_وريتير_MARC_وريتير": "pymarc.writer.MARCWriter",
    "بيمارك_وريتير_MARC_وريتير_اكتب": "pymarc.writer.MARCWriter.write",
    "بيمارك_وريتير_XML_وريتير": "pymarc.writer.XMLWriter",
    "بيمارك_وريتير_XML_وريتير_أغلق": "pymarc.writer.XMLWriter.close",
    "بيمارك_وريتير_XML_وريتير_اكتب": "pymarc.writer.XMLWriter.write",
    "بيمارك_وريتير_نص_وريتير": "pymarc.writer.TextWriter",
    "بيمارك_وريتير_نص_وريتير_اكتب": "pymarc.writer.TextWriter.write",
    "بيمارك_وريتير_وريتير": "pymarc.writer.Writer",
    "بيمارك_وريتير_وريتير_أغلق": "pymarc.writer.Writer.close",
    "بيمارك_وريتير_وريتير_اكتب": "pymarc.writer.Writer.write",
    "بيمارك_يكسيبتيونس_أساس_ادريس_نوت_فاوند": "pymarc.exceptions.BaseAddressNotFound",
    "بيمارك_يكسيبتيونس_أساس_ادريس_ينفاليد": "pymarc.exceptions.BaseAddressInvalid",
    "بيمارك_يكسيبتيونس_اكتب_نيدس_ريكورد": "pymarc.exceptions.WriteNeedsRecord",
    "بيمارك_يكسيبتيونس_باد_سوبفيلد_كود_وارنينج": "pymarc.exceptions.BadSubfieldCodeWarning",
    "بيمارك_يكسيبتيونس_باد_ليدير_قيمة": "pymarc.exceptions.BadLeaderValue",
    "بيمارك_يكسيبتيونس_بيمارك_استثناء": "pymarc.exceptions.PymarcException",
    "بيمارك_يكسيبتيونس_ترونكاتيد_ريكورد": "pymarc.exceptions.TruncatedRecord",
    "بيمارك_يكسيبتيونس_ريكورد_ديريكتوري_ينفاليد": "pymarc.exceptions.RecordDirectoryInvalid",
    "بيمارك_يكسيبتيونس_ريكورد_طول_ينفاليد": "pymarc.exceptions.RecordLengthInvalid",
    "بيمارك_يكسيبتيونس_ريكورد_ليدير_ينفاليد": "pymarc.exceptions.RecordLeaderInvalid",
    "بيمارك_يكسيبتيونس_فاتال_ريدير_خطأ": "pymarc.exceptions.FatalReaderError",
    "بيمارك_يكسيبتيونس_فيلد_نوت_فاوند": "pymarc.exceptions.FieldNotFound",
    "بيمارك_يكسيبتيونس_ميسينج_لينكيد_فيلدس": "pymarc.exceptions.MissingLinkedFields",
    "بيمارك_يكسيبتيونس_نهاية_من_ريكورد_نوت_فاوند": "pymarc.exceptions.EndOfRecordNotFound",
    "بيمارك_يكسيبتيونس_نو_اكتيف_ملف": "pymarc.exceptions.NoActiveFile",
    "بيمارك_يكسيبتيونس_نو_فيلدس_فاوند": "pymarc.exceptions.NoFieldsFound",
}

PYMARC_CONSTS = {
    "بيمارك_END_OF_FIELD": "pymarc.END_OF_FIELD",
    "بيمارك_END_OF_ريكورد": "pymarc.END_OF_RECORD",
    "بيمارك_MARC_XML_NS": "pymarc.MARC_XML_NS",
    "بيمارك_MARC_XML_ستشيما": "pymarc.MARC_XML_SCHEMA",
    "بيمارك_XSI_NS": "pymarc.XSI_NS",
    "بيمارك_ديريكتوري_ENTRY_LEN": "pymarc.DIRECTORY_ENTRY_LEN",
    "بيمارك_ريدير_END_OF_ريكورد": "pymarc.reader.END_OF_RECORD",
    "بيمارك_ريكورد_END_OF_FIELD": "pymarc.record.END_OF_FIELD",
    "بيمارك_ريكورد_END_OF_ريكورد": "pymarc.record.END_OF_RECORD",
    "بيمارك_ريكورد_ديريكتوري_ENTRY_LEN": "pymarc.record.DIRECTORY_ENTRY_LEN",
    "بيمارك_ريكورد_سوبفيلد_ينديكاتور": "pymarc.record.SUBFIELD_INDICATOR",
    "بيمارك_ريكورد_ليدير_LEN": "pymarc.record.LEADER_LEN",
    "بيمارك_سوبفيلد_ينديكاتور": "pymarc.SUBFIELD_INDICATOR",
    "بيمارك_فيلد_END_OF_FIELD": "pymarc.field.END_OF_FIELD",
    "بيمارك_فيلد_سوبفيلد_ينديكاتور": "pymarc.field.SUBFIELD_INDICATOR",
    "بيمارك_كونستانتس_END_OF_FIELD": "pymarc.constants.END_OF_FIELD",
    "بيمارك_كونستانتس_END_OF_ريكورد": "pymarc.constants.END_OF_RECORD",
    "بيمارك_كونستانتس_ديريكتوري_ENTRY_LEN": "pymarc.constants.DIRECTORY_ENTRY_LEN",
    "بيمارك_كونستانتس_سوبفيلد_ينديكاتور": "pymarc.constants.SUBFIELD_INDICATOR",
    "بيمارك_كونستانتس_ليدير_LEN": "pymarc.constants.LEADER_LEN",
    "بيمارك_ليدير_LEN": "pymarc.LEADER_LEN",
    "بيمارك_ليدير_ليدير_LEN": "pymarc.leader.LEADER_LEN",
    "بيمارك_ماركسمل_MARC_XML_NS": "pymarc.marcxml.MARC_XML_NS",
    "بيمارك_ماركسمل_MARC_XML_ستشيما": "pymarc.marcxml.MARC_XML_SCHEMA",
    "بيمارك_ماركسمل_XSI_NS": "pymarc.marcxml.XSI_NS",
}

IMPORT_MODULES = ['pymarc', 'pymarc.constants', 'pymarc.exceptions', 'pymarc.field', 'pymarc.leader', 'pymarc.marc8', 'pymarc.marcjson', 'pymarc.marcxml', 'pymarc.reader', 'pymarc.record', 'pymarc.writer']
IMPORT_CHECK = r"(?<![\w.])(?:pymarc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMARC_HELP = [
    "# pymarc - مكتبة pymarc للغة APL",
]

_PYMARC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymarc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMARC_CONSTS:
        return PYMARC_CONSTS[word]
    if word in PYMARC_FUNCS:
        return PYMARC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMARC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMARC_TOKEN.sub(_pymarc_replace, text)
