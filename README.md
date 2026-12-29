Last updated: 2026-12-14

# مكتبة pymarc للغة APL

مكتبة pymarc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymarc`.

## التثبيت

```
عمار مكتبة تحميل pymarc
```

أو من داخل مشروعك:

```apl
استورد pymarc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymarc`، فلازم تكون متسطبة:

```
pip install pymarc
```

## الكلمات اللي بتضيفها

**114 عنصراً عربياً** (الدوال: 89، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيمارك_ريدير_JSON_ريدير` | `pymarc.reader.JSONReader` | دالة |
| `بيمارك_ريدير_MARC_ريدير` | `pymarc.reader.MARCReader` | دالة |
| `بيمارك_ريدير_MARC_ريدير_أغلق` | `pymarc.reader.MARCReader.close` | دالة |
| `بيمارك_ريدير_MARC_ماكير_ريدير` | `pymarc.reader.MARCMakerReader` | دالة |
| `بيمارك_ريدير_ريدير` | `pymarc.reader.Reader` | دالة |
| `بيمارك_ريدير_طبّق_ريكوردس` | `pymarc.reader.map_records` | دالة |
| `بيمارك_ريكورد_ريكورد` | `pymarc.record.Record` | دالة |
| `بيمارك_ريكورد_ريكورد_أضف_فيلد` | `pymarc.record.Record.add_field` | دالة |
| `بيمارك_ريكورد_ريكورد_أضف_مجمّع_فيلد` | `pymarc.record.Record.add_grouped_field` | دالة |
| `بيمارك_ريكورد_ريكورد_أضف_ورديريد_فيلد` | `pymarc.record.Record.add_ordered_field` | دالة |
| `بيمارك_ريكورد_ريكورد_احذف_فيلد` | `pymarc.record.Record.remove_field` | دالة |
| `بيمارك_ريكورد_ريكورد_احذف_فيلدس` | `pymarc.record.Record.remove_fields` | دالة |
| `بيمارك_ريكورد_ريكورد_اس_جسون` | `pymarc.record.Record.as_json` | دالة |
| `بيمارك_ريكورد_ريكورد_اس_قاموس` | `pymarc.record.Record.as_dict` | دالة |
| `بيمارك_ريكورد_ريكورد_اس_مارك` | `pymarc.record.Record.as_marc` | دالة |
| `بيمارك_ريكورد_ريكورد_اس_مارك_21` | `pymarc.record.Record.as_marc21` | دالة |
| `بيمارك_ريكورد_ريكورد_جلب` | `pymarc.record.Record.get` | دالة |
| `بيمارك_ريكورد_ريكورد_جلب_فيلدس` | `pymarc.record.Record.get_fields` | دالة |
| `بيمارك_ريكورد_ريكورد_جلب_لينكيد_فيلدس` | `pymarc.record.Record.get_linked_fields` | دالة |
| `بيمارك_ريكورد_ريكورد_ديكود_مارك` | `pymarc.record.Record.decode_marc` | دالة |
| `بيمارك_ريكورد_طبّق_مارك_8_ريكورد` | `pymarc.record.map_marc8_record` | دالة |
| `بيمارك_ريكورد_نورماليز_سوبفيلد_كود` | `pymarc.record.normalize_subfield_code` | دالة |
| `بيمارك_فيلد_راو_فيلد` | `pymarc.field.RawField` | دالة |
| `بيمارك_فيلد_راو_فيلد_اس_مارك` | `pymarc.field.RawField.as_marc` | دالة |
| `بيمارك_فيلد_سوبفيلد` | `pymarc.field.Subfield` | دالة |
| `بيمارك_فيلد_طبّق_مارك_8_فيلد` | `pymarc.field.map_marc8_field` | دالة |
| `بيمارك_فيلد_فيلد` | `pymarc.field.Field` | دالة |
| `بيمارك_فيلد_فيلد_أضف_سوبفيلد` | `pymarc.field.Field.add_subfield` | دالة |
| `بيمارك_فيلد_فيلد_احذف_سوبفيلد` | `pymarc.field.Field.delete_subfield` | دالة |
| `بيمارك_فيلد_فيلد_اس_مارك` | `pymarc.field.Field.as_marc` | دالة |
| `بيمارك_فيلد_فيلد_اس_مارك_21` | `pymarc.field.Field.as_marc21` | دالة |
| `بيمارك_فيلد_فيلد_جلب` | `pymarc.field.Field.get` | دالة |
| `بيمارك_فيلد_فيلد_جلب_سوبفيلدس` | `pymarc.field.Field.get_subfields` | دالة |
| `بيمارك_فيلد_فيلد_سوبفيلدس_اس_قاموس` | `pymarc.field.Field.subfields_as_dict` | دالة |
| `بيمارك_فيلد_فيلد_فورمات_فيلد` | `pymarc.field.Field.format_field` | دالة |
| `بيمارك_فيلد_فيلد_قيمة` | `pymarc.field.Field.value` | دالة |
| `بيمارك_فيلد_فيلد_كونفيرت_ليجاسي_سوبفيلدس` | `pymarc.field.Field.convert_legacy_subfields` | دالة |
| `بيمارك_فيلد_فيلد_لينكاج_وكورينك_نوم` | `pymarc.field.Field.linkage_occurrence_num` | دالة |
| `بيمارك_فيلد_فيلد_هل_سوبجيكت_فيلد` | `pymarc.field.Field.is_subject_field` | دالة |
| `بيمارك_فيلد_فيلد_هل_كونترول_فيلد` | `pymarc.field.Field.is_control_field` | دالة |
| `بيمارك_فيلد_ينديكاتورس` | `pymarc.field.Indicators` | دالة |
| `بيمارك_ليدير_ليدير` | `pymarc.leader.Leader` | دالة |
| `بيمارك_مارك_8_MARC_8_إلى_ونيكود` | `pymarc.marc8.MARC8ToUnicode` | دالة |
| `بيمارك_مارك_8_MARC_8_إلى_ونيكود_ترانسلات` | `pymarc.marc8.MARC8ToUnicode.translate` | دالة |
| `بيمارك_مارك_8_مارك_8_إلى_ونيكود` | `pymarc.marc8.marc8_to_unicode` | دالة |
| `بيمارك_ماركجسون_JSON_هاندلير` | `pymarc.marcjson.JSONHandler` | دالة |
| `بيمارك_ماركجسون_JSON_هاندلير_بروسيس_ريكورد` | `pymarc.marcjson.JSONHandler.process_record` | دالة |
| `بيمارك_ماركجسون_JSON_هاندلير_يليمينت` | `pymarc.marcjson.JSONHandler.element` | دالة |
| `بيمارك_ماركجسون_JSON_هاندلير_يليمينتس` | `pymarc.marcjson.JSONHandler.elements` | دالة |
| `بيمارك_ماركجسون_بارس_جسون_إلى_اري` | `pymarc.marcjson.parse_json_to_array` | دالة |
| `بيمارك_ماركسمل_بارس_كسمل` | `pymarc.marcxml.parse_xml` | دالة |
| `بيمارك_ماركسمل_بارس_كسمل_إلى_اري` | `pymarc.marcxml.parse_xml_to_array` | دالة |
| `بيمارك_ماركسمل_ريكورد_إلى_كسمل` | `pymarc.marcxml.record_to_xml` | دالة |
| `بيمارك_ماركسمل_ريكورد_إلى_كسمل_نود` | `pymarc.marcxml.record_to_xml_node` | دالة |
| `بيمارك_ماركسمل_طبّق_كسمل` | `pymarc.marcxml.map_xml` | دالة |
| `بيمارك_ماركسمل_كسمل_هاندلير` | `pymarc.marcxml.XmlHandler` | دالة |
| `بيمارك_ماركسمل_كسمل_هاندلير_بدء_يليمينت_NS` | `pymarc.marcxml.XmlHandler.startElementNS` | دالة |
| `بيمارك_ماركسمل_كسمل_هاندلير_بروسيس_ريكورد` | `pymarc.marcxml.XmlHandler.process_record` | دالة |
| `بيمارك_ماركسمل_كسمل_هاندلير_تشاراكتيرس` | `pymarc.marcxml.XmlHandler.characters` | دالة |
| `بيمارك_ماركسمل_كسمل_هاندلير_نهاية_يليمينت_NS` | `pymarc.marcxml.XmlHandler.endElementNS` | دالة |
| `بيمارك_وريتير_JSON_وريتير` | `pymarc.writer.JSONWriter` | دالة |
| `بيمارك_وريتير_JSON_وريتير_أغلق` | `pymarc.writer.JSONWriter.close` | دالة |
| `بيمارك_وريتير_JSON_وريتير_اكتب` | `pymarc.writer.JSONWriter.write` | دالة |
| `بيمارك_وريتير_MARC_وريتير` | `pymarc.writer.MARCWriter` | دالة |
| `بيمارك_وريتير_MARC_وريتير_اكتب` | `pymarc.writer.MARCWriter.write` | دالة |
| `بيمارك_وريتير_XML_وريتير` | `pymarc.writer.XMLWriter` | دالة |
| `بيمارك_وريتير_XML_وريتير_أغلق` | `pymarc.writer.XMLWriter.close` | دالة |
| `بيمارك_وريتير_XML_وريتير_اكتب` | `pymarc.writer.XMLWriter.write` | دالة |
| `بيمارك_وريتير_نص_وريتير` | `pymarc.writer.TextWriter` | دالة |
| `بيمارك_وريتير_نص_وريتير_اكتب` | `pymarc.writer.TextWriter.write` | دالة |
| `بيمارك_وريتير_وريتير` | `pymarc.writer.Writer` | دالة |
| `بيمارك_وريتير_وريتير_أغلق` | `pymarc.writer.Writer.close` | دالة |
| `بيمارك_وريتير_وريتير_اكتب` | `pymarc.writer.Writer.write` | دالة |
| `بيمارك_يكسيبتيونس_أساس_ادريس_نوت_فاوند` | `pymarc.exceptions.BaseAddressNotFound` | دالة |
| `بيمارك_يكسيبتيونس_أساس_ادريس_ينفاليد` | `pymarc.exceptions.BaseAddressInvalid` | دالة |
| `بيمارك_يكسيبتيونس_اكتب_نيدس_ريكورد` | `pymarc.exceptions.WriteNeedsRecord` | دالة |
| `بيمارك_يكسيبتيونس_باد_سوبفيلد_كود_وارنينج` | `pymarc.exceptions.BadSubfieldCodeWarning` | دالة |
| `بيمارك_يكسيبتيونس_باد_ليدير_قيمة` | `pymarc.exceptions.BadLeaderValue` | دالة |
| `بيمارك_يكسيبتيونس_بيمارك_استثناء` | `pymarc.exceptions.PymarcException` | دالة |
| `بيمارك_يكسيبتيونس_ترونكاتيد_ريكورد` | `pymarc.exceptions.TruncatedRecord` | دالة |
| `بيمارك_يكسيبتيونس_ريكورد_ديريكتوري_ينفاليد` | `pymarc.exceptions.RecordDirectoryInvalid` | دالة |
| `بيمارك_يكسيبتيونس_ريكورد_طول_ينفاليد` | `pymarc.exceptions.RecordLengthInvalid` | دالة |
| `بيمارك_يكسيبتيونس_ريكورد_ليدير_ينفاليد` | `pymarc.exceptions.RecordLeaderInvalid` | دالة |
| `بيمارك_يكسيبتيونس_فاتال_ريدير_خطأ` | `pymarc.exceptions.FatalReaderError` | دالة |
| `بيمارك_يكسيبتيونس_فيلد_نوت_فاوند` | `pymarc.exceptions.FieldNotFound` | دالة |
| `بيمارك_يكسيبتيونس_ميسينج_لينكيد_فيلدس` | `pymarc.exceptions.MissingLinkedFields` | دالة |
| `بيمارك_يكسيبتيونس_نهاية_من_ريكورد_نوت_فاوند` | `pymarc.exceptions.EndOfRecordNotFound` | دالة |
| `بيمارك_يكسيبتيونس_نو_اكتيف_ملف` | `pymarc.exceptions.NoActiveFile` | دالة |
| `بيمارك_يكسيبتيونس_نو_فيلدس_فاوند` | `pymarc.exceptions.NoFieldsFound` | دالة |
| `بيمارك_END_OF_FIELD` | `pymarc.END_OF_FIELD` | ثابت |
| `بيمارك_END_OF_ريكورد` | `pymarc.END_OF_RECORD` | ثابت |
| `بيمارك_MARC_XML_NS` | `pymarc.MARC_XML_NS` | ثابت |
| `بيمارك_MARC_XML_ستشيما` | `pymarc.MARC_XML_SCHEMA` | ثابت |
| `بيمارك_XSI_NS` | `pymarc.XSI_NS` | ثابت |
| `بيمارك_ديريكتوري_ENTRY_LEN` | `pymarc.DIRECTORY_ENTRY_LEN` | ثابت |
| `بيمارك_ريدير_END_OF_ريكورد` | `pymarc.reader.END_OF_RECORD` | ثابت |
| `بيمارك_ريكورد_END_OF_FIELD` | `pymarc.record.END_OF_FIELD` | ثابت |
| `بيمارك_ريكورد_END_OF_ريكورد` | `pymarc.record.END_OF_RECORD` | ثابت |
| `بيمارك_ريكورد_ديريكتوري_ENTRY_LEN` | `pymarc.record.DIRECTORY_ENTRY_LEN` | ثابت |
| `بيمارك_ريكورد_سوبفيلد_ينديكاتور` | `pymarc.record.SUBFIELD_INDICATOR` | ثابت |
| `بيمارك_ريكورد_ليدير_LEN` | `pymarc.record.LEADER_LEN` | ثابت |
| `بيمارك_سوبفيلد_ينديكاتور` | `pymarc.SUBFIELD_INDICATOR` | ثابت |
| `بيمارك_فيلد_END_OF_FIELD` | `pymarc.field.END_OF_FIELD` | ثابت |
| `بيمارك_فيلد_سوبفيلد_ينديكاتور` | `pymarc.field.SUBFIELD_INDICATOR` | ثابت |
| `بيمارك_كونستانتس_END_OF_FIELD` | `pymarc.constants.END_OF_FIELD` | ثابت |
| `بيمارك_كونستانتس_END_OF_ريكورد` | `pymarc.constants.END_OF_RECORD` | ثابت |
| `بيمارك_كونستانتس_ديريكتوري_ENTRY_LEN` | `pymarc.constants.DIRECTORY_ENTRY_LEN` | ثابت |
| `بيمارك_كونستانتس_سوبفيلد_ينديكاتور` | `pymarc.constants.SUBFIELD_INDICATOR` | ثابت |
| `بيمارك_كونستانتس_ليدير_LEN` | `pymarc.constants.LEADER_LEN` | ثابت |
| `بيمارك_ليدير_LEN` | `pymarc.LEADER_LEN` | ثابت |
| `بيمارك_ليدير_ليدير_LEN` | `pymarc.leader.LEADER_LEN` | ثابت |
| `بيمارك_ماركسمل_MARC_XML_NS` | `pymarc.marcxml.MARC_XML_NS` | ثابت |
| `بيمارك_ماركسمل_MARC_XML_ستشيما` | `pymarc.marcxml.MARC_XML_SCHEMA` | ثابت |
| `بيمارك_ماركسمل_XSI_NS` | `pymarc.marcxml.XSI_NS` | ثابت |
