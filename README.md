# مكتبة debian_inspector للغة APL

مكتبة debian_inspector للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `debian_inspector`.

## التثبيت

```
عمار مكتبة تحميل debian_inspector
```

أو من داخل مشروعك:

```apl
استورد debian_inspector
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `debian_inspector`، فلازم تكون متسطبة:

```
pip install debian_inspector
```

## الكلمات اللي بتضيفها

**172 عنصراً عربياً** (الدوال: 171، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديبيان_ينسبيكتور_باكاج_جد_لاتيست_فيرسيون` | `debian_inspector.package.find_latest_version` | دالة |
| `ديبيان_ينسبيكتور_باكاج_جد_لاتيست_فيرسيونس` | `debian_inspector.package.find_latest_versions` | دالة |
| `ديبيان_ينسبيكتور_باكاج_جلب_نفا` | `debian_inspector.package.get_nva` | دالة |
| `ديبيان_ينسبيكتور_باكاج_ديب_ارتشيف` | `debian_inspector.package.DebArchive` | دالة |
| `ديبيان_ينسبيكتور_باكاج_ديب_ارتشيف_إلى_صف` | `debian_inspector.package.DebArchive.to_tuple` | دالة |
| `ديبيان_ينسبيكتور_باكاج_ديب_ارتشيف_إلى_قاموس` | `debian_inspector.package.DebArchive.to_dict` | دالة |
| `ديبيان_ينسبيكتور_باكاج_ديب_ارتشيف_فروم_فيلينام` | `debian_inspector.package.DebArchive.from_filename` | دالة |
| `ديبيان_ينسبيكتور_باكاج_طابق_ريلاتيونشيبس` | `debian_inspector.package.match_relationships` | دالة |
| `ديبيان_ينسبيكتور_باكاج_كود_ارتشيف` | `debian_inspector.package.CodeArchive` | دالة |
| `ديبيان_ينسبيكتور_باكاج_كود_ارتشيف_إلى_صف` | `debian_inspector.package.CodeArchive.to_tuple` | دالة |
| `ديبيان_ينسبيكتور_باكاج_كود_ارتشيف_إلى_قاموس` | `debian_inspector.package.CodeArchive.to_dict` | دالة |
| `ديبيان_ينسبيكتور_باكاج_كود_ارتشيف_فروم_فيلينام` | `debian_inspector.package.CodeArchive.from_filename` | دالة |
| `ديبيان_ينسبيكتور_باكاج_كود_ميتاداتا` | `debian_inspector.package.CodeMetadata` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_جلب_باراجرافس_اس_فيلد_جراوبس` | `debian_inspector.deb822.get_paragraphs_as_field_groups` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_جلب_باراجرافس_اس_فيلد_جراوبس_فروم_أسطر` | `debian_inspector.deb822.get_paragraphs_as_field_groups_from_lines` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_جلب_باراجرافس_اس_فيلد_جراوبس_فروم_ملف` | `debian_inspector.deb822.get_paragraphs_as_field_groups_from_file` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد` | `debian_inspector.deb822.Deb822Field` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد_أضف_كونتينواتيون_سطر` | `debian_inspector.deb822.Deb822Field.add_continuation_line` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد_إلى_قاموس` | `debian_inspector.deb822.Deb822Field.to_dict` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد_رستريب` | `debian_inspector.deb822.Deb822Field.rstrip` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد_فروم_سطر` | `debian_inspector.deb822.Deb822Field.from_line` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_كلين_فيلدس` | `debian_inspector.deb822.clean_fields` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر` | `debian_inspector.deb822.NumberedLine` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_أسطر_فروم_نص` | `debian_inspector.deb822.NumberedLine.lines_from_text` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_إلى_قاموس` | `debian_inspector.deb822.NumberedLine.to_dict` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_هل_بلانك` | `debian_inspector.deb822.NumberedLine.is_blank` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_هل_فيلد_ديكلاراتيون` | `debian_inspector.deb822.NumberedLine.is_field_declaration` | دالة |
| `ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_هل_فيلد_كونتينواتيون` | `debian_inspector.deb822.NumberedLine.is_field_continuation` | دالة |
| `ديبيان_ينسبيكتور_ديبس_اند_ريلاتيونشيبس` | `debian_inspector.deps.AndRelationships` | دالة |
| `ديبيان_ينسبيكتور_ديبس_اند_ريلاتيونشيبس_مطابقات` | `debian_inspector.deps.AndRelationships.matches` | دالة |
| `ديبيان_ينسبيكتور_ديبس_بارس_التيرناتيفيس` | `debian_inspector.deps.parse_alternatives` | دالة |
| `ديبيان_ينسبيكتور_ديبس_بارس_ديبيندس` | `debian_inspector.deps.parse_depends` | دالة |
| `ديبيان_ينسبيكتور_ديبس_بارس_ريلاتيونشيب` | `debian_inspector.deps.parse_relationship` | دالة |
| `ديبيان_ينسبيكتور_ديبس_ريلاتيونشيب` | `debian_inspector.deps.Relationship` | دالة |
| `ديبيان_ينسبيكتور_ديبس_ريلاتيونشيب_إلى_قاموس` | `debian_inspector.deps.Relationship.to_dict` | دالة |
| `ديبيان_ينسبيكتور_ديبس_ريلاتيونشيب_مطابقات` | `debian_inspector.deps.Relationship.matches` | دالة |
| `ديبيان_ينسبيكتور_ديبس_فيرسيونيد_ريلاتيونشيب` | `debian_inspector.deps.VersionedRelationship` | دالة |
| `ديبيان_ينسبيكتور_ديبس_فيرسيونيد_ريلاتيونشيب_مطابقات` | `debian_inspector.deps.VersionedRelationship.matches` | دالة |
| `ديبيان_ينسبيكتور_ديبس_مجرد_ريلاتيونشيب` | `debian_inspector.deps.AbstractRelationship` | دالة |
| `ديبيان_ينسبيكتور_ديبس_مجرد_ريلاتيونشيب_مطابقات` | `debian_inspector.deps.AbstractRelationship.matches` | دالة |
| `ديبيان_ينسبيكتور_ديبس_مولتيبل_ريلاتيونشيب` | `debian_inspector.deps.MultipleRelationship` | دالة |
| `ديبيان_ينسبيكتور_ديبس_مولتيبل_ريلاتيونشيب_فروم_ريلاتيونشيبس` | `debian_inspector.deps.MultipleRelationship.from_relationships` | دالة |
| `ديبيان_ينسبيكتور_ديبس_ور_ريلاتيونشيبس` | `debian_inspector.deps.OrRelationships` | دالة |
| `ديبيان_ينسبيكتور_ديبس_ور_ريلاتيونشيبس_مطابقات` | `debian_inspector.deps.OrRelationships.matches` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_أي_وهيت_سباك_سيباراتيد_فيلد` | `debian_inspector.debcon.AnyWhiteSpaceSeparatedField` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_أي_وهيت_سباك_سيباراتيد_فيلد_دومبس` | `debian_inspector.debcon.AnyWhiteSpaceSeparatedField.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_أي_وهيت_سباك_سيباراتيد_فيلد_فروم_قيمة` | `debian_inspector.debcon.AnyWhiteSpaceSeparatedField.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_اس_فورماتيد_أسطر` | `debian_inspector.debcon.as_formatted_lines` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_اس_فورماتيد_نص` | `debian_inspector.debcon.as_formatted_text` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_اقرأ_نص_ملف` | `debian_inspector.debcon.read_text_file` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_بارس_كونترول_فيلدس` | `debian_inspector.debcon.parse_control_fields` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_جلب_باراجراف_بيانات` | `debian_inspector.debcon.get_paragraph_data` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_جلب_باراجراف_بيانات_فروم_ملف` | `debian_inspector.debcon.get_paragraph_data_from_file` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_جلب_باراجرافس_بيانات` | `debian_inspector.debcon.get_paragraphs_data` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_جلب_باراجرافس_بيانات_فروم_ملف` | `debian_inspector.debcon.get_paragraphs_data_from_file` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_حمّل_كونترول_ملف` | `debian_inspector.debcon.load_control_file` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ديبيان_822` | `debian_inspector.debcon.Debian822` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ديبيان_822_إلى_قاموس` | `debian_inspector.debcon.Debian822.to_dict` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ديبيان_822_دومبس` | `debian_inspector.debcon.Debian822.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ديبيان_822_فروم_ملف` | `debian_inspector.debcon.Debian822.from_file` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ديبيان_822_فروم_نص` | `debian_inspector.debcon.Debian822.from_string` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ديبيان_822_فرّغ` | `debian_inspector.debcon.Debian822.dump` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ديسكريبتيون_فيلد` | `debian_inspector.debcon.DescriptionField` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ديسكريبتيون_فيلد_دومبس` | `debian_inspector.debcon.DescriptionField.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ديسكريبتيون_فيلد_فروم_قيمة` | `debian_inspector.debcon.DescriptionField.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سباك_سيباراتيد` | `debian_inspector.debcon.space_separated` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سطر_اند_سباك_سيباراتيد_فيلد` | `debian_inspector.debcon.LineAndSpaceSeparatedField` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سطر_اند_سباك_سيباراتيد_فيلد_دومبس` | `debian_inspector.debcon.LineAndSpaceSeparatedField.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سطر_اند_سباك_سيباراتيد_فيلد_فروم_قيمة` | `debian_inspector.debcon.LineAndSpaceSeparatedField.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سطر_سيباراتيد` | `debian_inspector.debcon.line_separated` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سطر_سيباراتيد_فيلد` | `debian_inspector.debcon.LineSeparatedField` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سطر_سيباراتيد_فيلد_دومبس` | `debian_inspector.debcon.LineSeparatedField.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سطر_سيباراتيد_فيلد_فروم_قيمة` | `debian_inspector.debcon.LineSeparatedField.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سينجل_سطر_فيلد` | `debian_inspector.debcon.SingleLineField` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سينجل_سطر_فيلد_دومبس` | `debian_inspector.debcon.SingleLineField.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_سينجل_سطر_فيلد_فروم_قيمة` | `debian_inspector.debcon.SingleLineField.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فاصلة_سباك_سيباراتيد` | `debian_inspector.debcon.comma_space_separated` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فاصلة_سيباراتيد` | `debian_inspector.debcon.comma_separated` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فروم_فورماتيد_أسطر` | `debian_inspector.debcon.from_formatted_lines` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فروم_فورماتيد_نص` | `debian_inspector.debcon.from_formatted_text` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فورماتيد_نص_فيلد` | `debian_inspector.debcon.FormattedTextField` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فورماتيد_نص_فيلد_دومبس` | `debian_inspector.debcon.FormattedTextField.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فورماتيد_نص_فيلد_فروم_قيمة` | `debian_inspector.debcon.FormattedTextField.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فيلد_ميكسين` | `debian_inspector.debcon.FieldMixin` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فيلد_ميكسين_اتريب` | `debian_inspector.debcon.FieldMixin.attrib` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فيلد_ميكسين_دومبس` | `debian_inspector.debcon.FieldMixin.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فيلد_ميكسين_فروم_قيمة` | `debian_inspector.debcon.FieldMixin.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فيليس_فيلد` | `debian_inspector.debcon.FilesField` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فيليس_فيلد_دومبس` | `debian_inspector.debcon.FilesField.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_فيليس_فيلد_فروم_قيمة` | `debian_inspector.debcon.FilesField.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_قسّم_ين_باراجرافس` | `debian_inspector.debcon.split_in_paragraphs` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_كوليكت_فيليس` | `debian_inspector.debcon.collect_files` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_كوليكت_ملف` | `debian_inspector.debcon.collect_file` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ملف` | `debian_inspector.debcon.File` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ملف_فيلد` | `debian_inspector.debcon.FileField` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ملف_فيلد_دومبس` | `debian_inspector.debcon.FileField.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_ملف_فيلد_فروم_قيمة` | `debian_inspector.debcon.FileField.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_مينتينير_فيلد` | `debian_inspector.debcon.MaintainerField` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_مينتينير_فيلد_دومبس` | `debian_inspector.debcon.MaintainerField.dumps` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_مينتينير_فيلد_فروم_قيمة` | `debian_inspector.debcon.MaintainerField.from_value` | دالة |
| `ديبيان_ينسبيكتور_ديبكون_نورماليز_كونترول_فيلد_اسم` | `debian_inspector.debcon.normalize_control_field_name` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_جلب_ديجيت_بريفيكس` | `debian_inspector.version.get_digit_prefix` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_جلب_نون_ديجيت_بريفيكس` | `debian_inspector.version.get_non_digit_prefix` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_فيرسيون` | `debian_inspector.version.Version` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_فيرسيون_إلى_قاموس` | `debian_inspector.version.Version.to_dict` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_فيرسيون_صف` | `debian_inspector.version.Version.tuple` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_فيرسيون_فروم_نص` | `debian_inspector.version.Version.from_string` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_فيرسيون_كومبار` | `debian_inspector.version.Version.compare` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_كومبار_سترينجس` | `debian_inspector.version.compare_strings` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_كومبار_سترينجس_مفتاح` | `debian_inspector.version.compare_strings_key` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_كومبار_فيرسيون_وبجيكتس` | `debian_inspector.version.compare_version_objects` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_كومبار_فيرسيونس` | `debian_inspector.version.compare_versions` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_كومبار_فيرسيونس_مفتاح` | `debian_inspector.version.compare_versions_key` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_كويرك_فيرسيون` | `debian_inspector.version.coerce_version` | دالة |
| `ديبيان_ينسبيكتور_فيرسيون_يفال_كونسترينت` | `debian_inspector.version.eval_constraint` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف` | `debian_inspector.copyright.BaseParagraph` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_إلى_قاموس` | `debian_inspector.copyright.BaseParagraph.to_dict` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_جلب_أول_آخر_سطر_أرقام` | `debian_inspector.copyright.BaseParagraph.get_first_last_line_numbers` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_جلب_فيلد_سطر_أرقام` | `debian_inspector.copyright.BaseParagraph.get_field_line_numbers` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_جلب_فيلد_ناميس` | `debian_inspector.copyright.BaseParagraph.get_field_names` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_دومبس` | `debian_inspector.copyright.BaseParagraph.dumps` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_فروم_فيلدس` | `debian_inspector.copyright.BaseParagraph.from_fields` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_فروم_قاموس` | `debian_inspector.copyright.BaseParagraph.from_dict` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_هل_يمبتي` | `debian_inspector.copyright.BaseParagraph.is_empty` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_يملك_يكسترا_بيانات` | `debian_inspector.copyright.BaseParagraph.has_extra_data` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت` | `debian_inspector.copyright.DebianCopyright` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_إلى_قاموس` | `debian_inspector.copyright.DebianCopyright.to_dict` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_جلب_هيدير` | `debian_inspector.copyright.DebianCopyright.get_header` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_دومبس` | `debian_inspector.copyright.DebianCopyright.dumps` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_فروم_فيلدس_جراوبس` | `debian_inspector.copyright.DebianCopyright.from_fields_groups` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_فروم_ملف` | `debian_inspector.copyright.DebianCopyright.from_file` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_فروم_نص` | `debian_inspector.copyright.DebianCopyright.from_text` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_فولد_كونتيجواوس_يمبتي_ليسينس_فولويد_حسب_ونكنون` | `debian_inspector.copyright.DebianCopyright.fold_contiguous_empty_license_followed_by_unknown` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_ميرج_كونتيجواوس_ونكنون_باراجرافس` | `debian_inspector.copyright.DebianCopyright.merge_contiguous_unknown_paragraphs` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_هل_فاليد` | `debian_inspector.copyright.DebianCopyright.is_valid` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كاتش_كل_باراجراف` | `debian_inspector.copyright.CatchAllParagraph` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كاتش_كل_باراجراف_فروم_فيلدس` | `debian_inspector.copyright.CatchAllParagraph.from_fields` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كاتش_كل_باراجراف_هل_فاليد` | `debian_inspector.copyright.CatchAllParagraph.is_valid` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كاتش_كل_باراجراف_هل_كل_ونكنون` | `debian_inspector.copyright.CatchAllParagraph.is_all_unknown` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ستاتيمينت_فيلد` | `debian_inspector.copyright.CopyrightStatementField` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ستاتيمينت_فيلد_دومبس` | `debian_inspector.copyright.CopyrightStatementField.dumps` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ستاتيمينت_فيلد_فروم_قيمة` | `debian_inspector.copyright.CopyrightStatementField.from_value` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيلد` | `debian_inspector.copyright.CopyrightField` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيلد_دومبس` | `debian_inspector.copyright.CopyrightField.dumps` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيلد_فروم_قيمة` | `debian_inspector.copyright.CopyrightField.from_value` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيليس_باراجراف` | `debian_inspector.copyright.CopyrightFilesParagraph` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيليس_باراجراف_دومبس` | `debian_inspector.copyright.CopyrightFilesParagraph.dumps` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيليس_باراجراف_هل_فاليد` | `debian_inspector.copyright.CopyrightFilesParagraph.is_valid` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيليس_باراجراف_هل_يمبتي` | `debian_inspector.copyright.CopyrightFilesParagraph.is_empty` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ليسينس_باراجراف` | `debian_inspector.copyright.CopyrightLicenseParagraph` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ليسينس_باراجراف_دومبس` | `debian_inspector.copyright.CopyrightLicenseParagraph.dumps` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ليسينس_باراجراف_هل_فاليد` | `debian_inspector.copyright.CopyrightLicenseParagraph.is_valid` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ليسينس_باراجراف_هل_يمبتي` | `debian_inspector.copyright.CopyrightLicenseParagraph.is_empty` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_هيدير_باراجراف` | `debian_inspector.copyright.CopyrightHeaderParagraph` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_هيدير_باراجراف_هل_فاليد` | `debian_inspector.copyright.CopyrightHeaderParagraph.is_valid` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ليسينس_فيلد` | `debian_inspector.copyright.LicenseField` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ليسينس_فيلد_دومبس` | `debian_inspector.copyright.LicenseField.dumps` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ليسينس_فيلد_فروم_قيمة` | `debian_inspector.copyright.LicenseField.from_value` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_ليسينس_فيلد_يملك_دوك_ريفيرينك` | `debian_inspector.copyright.LicenseField.has_doc_reference` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_مينتينير_فيلد` | `debian_inspector.copyright.MaintainerField` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_مينتينير_فيلد_دومبس` | `debian_inspector.copyright.MaintainerField.dumps` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_مينتينير_فيلد_فروم_قيمة` | `debian_inspector.copyright.MaintainerField.from_value` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_هل_سنة_مدى` | `debian_inspector.copyright.is_year_range` | دالة |
| `ديبيان_ينسبيكتور_كوبيريغت_هل_ماتشين_ريدابل_كوبيريغت` | `debian_inspector.copyright.is_machine_readable_copyright` | دالة |
| `ديبيان_ينسبيكتور_كوفيراج_كوفيراج` | `debian_inspector.coverage.Coverage` | دالة |
| `ديبيان_ينسبيكتور_كوفيراج_كوفيراج_كومبوت` | `debian_inspector.coverage.Coverage.compute` | دالة |
| `ديبيان_ينسبيكتور_كوفيراج_كوفيراج_هل_بيرفيكت` | `debian_inspector.coverage.Coverage.is_perfect` | دالة |
| `ديبيان_ينسبيكتور_كونتينتس_بارس_كونتينتس` | `debian_inspector.contents.parse_contents` | دالة |
| `ديبيان_ينسبيكتور_وتيلس_جد_ديبيان_ارتشيتيكتور` | `debian_inspector.utils.find_debian_architecture` | دالة |
| `ديبيان_ينسبيكتور_ونسيجن_احذف_سيجناتور` | `debian_inspector.unsign.remove_signature` | دالة |
| `ديبيان_ينسبيكتور_ونسيجن_هل_سيجنيد` | `debian_inspector.unsign.is_signed` | دالة |
| `ديبيان_ينسبيكتور_ديبس_ارتشيتيكتور_ريستريكتيونس_ميساج` | `debian_inspector.deps.ARCHITECTURE_RESTRICTIONS_MESSAGE` | ثابت |
