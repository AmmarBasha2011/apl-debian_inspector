"""مولّد تلقائياً — مكتبة debian_inspector لـ APL.

مكتبة debian_inspector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية debian_inspector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEBIAN_INSPECTOR_FUNCS = {
    "ديبيان_ينسبيكتور_باكاج_جد_لاتيست_فيرسيون": "debian_inspector.package.find_latest_version",
    "ديبيان_ينسبيكتور_باكاج_جد_لاتيست_فيرسيونس": "debian_inspector.package.find_latest_versions",
    "ديبيان_ينسبيكتور_باكاج_جلب_نفا": "debian_inspector.package.get_nva",
    "ديبيان_ينسبيكتور_باكاج_ديب_ارتشيف": "debian_inspector.package.DebArchive",
    "ديبيان_ينسبيكتور_باكاج_ديب_ارتشيف_إلى_صف": "debian_inspector.package.DebArchive.to_tuple",
    "ديبيان_ينسبيكتور_باكاج_ديب_ارتشيف_إلى_قاموس": "debian_inspector.package.DebArchive.to_dict",
    "ديبيان_ينسبيكتور_باكاج_ديب_ارتشيف_فروم_فيلينام": "debian_inspector.package.DebArchive.from_filename",
    "ديبيان_ينسبيكتور_باكاج_طابق_ريلاتيونشيبس": "debian_inspector.package.match_relationships",
    "ديبيان_ينسبيكتور_باكاج_كود_ارتشيف": "debian_inspector.package.CodeArchive",
    "ديبيان_ينسبيكتور_باكاج_كود_ارتشيف_إلى_صف": "debian_inspector.package.CodeArchive.to_tuple",
    "ديبيان_ينسبيكتور_باكاج_كود_ارتشيف_إلى_قاموس": "debian_inspector.package.CodeArchive.to_dict",
    "ديبيان_ينسبيكتور_باكاج_كود_ارتشيف_فروم_فيلينام": "debian_inspector.package.CodeArchive.from_filename",
    "ديبيان_ينسبيكتور_باكاج_كود_ميتاداتا": "debian_inspector.package.CodeMetadata",
    "ديبيان_ينسبيكتور_ديب_822_جلب_باراجرافس_اس_فيلد_جراوبس": "debian_inspector.deb822.get_paragraphs_as_field_groups",
    "ديبيان_ينسبيكتور_ديب_822_جلب_باراجرافس_اس_فيلد_جراوبس_فروم_أسطر": "debian_inspector.deb822.get_paragraphs_as_field_groups_from_lines",
    "ديبيان_ينسبيكتور_ديب_822_جلب_باراجرافس_اس_فيلد_جراوبس_فروم_ملف": "debian_inspector.deb822.get_paragraphs_as_field_groups_from_file",
    "ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد": "debian_inspector.deb822.Deb822Field",
    "ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد_أضف_كونتينواتيون_سطر": "debian_inspector.deb822.Deb822Field.add_continuation_line",
    "ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد_إلى_قاموس": "debian_inspector.deb822.Deb822Field.to_dict",
    "ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد_رستريب": "debian_inspector.deb822.Deb822Field.rstrip",
    "ديبيان_ينسبيكتور_ديب_822_ديب_822_فيلد_فروم_سطر": "debian_inspector.deb822.Deb822Field.from_line",
    "ديبيان_ينسبيكتور_ديب_822_كلين_فيلدس": "debian_inspector.deb822.clean_fields",
    "ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر": "debian_inspector.deb822.NumberedLine",
    "ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_أسطر_فروم_نص": "debian_inspector.deb822.NumberedLine.lines_from_text",
    "ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_إلى_قاموس": "debian_inspector.deb822.NumberedLine.to_dict",
    "ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_هل_بلانك": "debian_inspector.deb822.NumberedLine.is_blank",
    "ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_هل_فيلد_ديكلاراتيون": "debian_inspector.deb822.NumberedLine.is_field_declaration",
    "ديبيان_ينسبيكتور_ديب_822_نومبيريد_سطر_هل_فيلد_كونتينواتيون": "debian_inspector.deb822.NumberedLine.is_field_continuation",
    "ديبيان_ينسبيكتور_ديبس_اند_ريلاتيونشيبس": "debian_inspector.deps.AndRelationships",
    "ديبيان_ينسبيكتور_ديبس_اند_ريلاتيونشيبس_مطابقات": "debian_inspector.deps.AndRelationships.matches",
    "ديبيان_ينسبيكتور_ديبس_بارس_التيرناتيفيس": "debian_inspector.deps.parse_alternatives",
    "ديبيان_ينسبيكتور_ديبس_بارس_ديبيندس": "debian_inspector.deps.parse_depends",
    "ديبيان_ينسبيكتور_ديبس_بارس_ريلاتيونشيب": "debian_inspector.deps.parse_relationship",
    "ديبيان_ينسبيكتور_ديبس_ريلاتيونشيب": "debian_inspector.deps.Relationship",
    "ديبيان_ينسبيكتور_ديبس_ريلاتيونشيب_إلى_قاموس": "debian_inspector.deps.Relationship.to_dict",
    "ديبيان_ينسبيكتور_ديبس_ريلاتيونشيب_مطابقات": "debian_inspector.deps.Relationship.matches",
    "ديبيان_ينسبيكتور_ديبس_فيرسيونيد_ريلاتيونشيب": "debian_inspector.deps.VersionedRelationship",
    "ديبيان_ينسبيكتور_ديبس_فيرسيونيد_ريلاتيونشيب_مطابقات": "debian_inspector.deps.VersionedRelationship.matches",
    "ديبيان_ينسبيكتور_ديبس_مجرد_ريلاتيونشيب": "debian_inspector.deps.AbstractRelationship",
    "ديبيان_ينسبيكتور_ديبس_مجرد_ريلاتيونشيب_مطابقات": "debian_inspector.deps.AbstractRelationship.matches",
    "ديبيان_ينسبيكتور_ديبس_مولتيبل_ريلاتيونشيب": "debian_inspector.deps.MultipleRelationship",
    "ديبيان_ينسبيكتور_ديبس_مولتيبل_ريلاتيونشيب_فروم_ريلاتيونشيبس": "debian_inspector.deps.MultipleRelationship.from_relationships",
    "ديبيان_ينسبيكتور_ديبس_ور_ريلاتيونشيبس": "debian_inspector.deps.OrRelationships",
    "ديبيان_ينسبيكتور_ديبس_ور_ريلاتيونشيبس_مطابقات": "debian_inspector.deps.OrRelationships.matches",
    "ديبيان_ينسبيكتور_ديبكون_أي_وهيت_سباك_سيباراتيد_فيلد": "debian_inspector.debcon.AnyWhiteSpaceSeparatedField",
    "ديبيان_ينسبيكتور_ديبكون_أي_وهيت_سباك_سيباراتيد_فيلد_دومبس": "debian_inspector.debcon.AnyWhiteSpaceSeparatedField.dumps",
    "ديبيان_ينسبيكتور_ديبكون_أي_وهيت_سباك_سيباراتيد_فيلد_فروم_قيمة": "debian_inspector.debcon.AnyWhiteSpaceSeparatedField.from_value",
    "ديبيان_ينسبيكتور_ديبكون_اس_فورماتيد_أسطر": "debian_inspector.debcon.as_formatted_lines",
    "ديبيان_ينسبيكتور_ديبكون_اس_فورماتيد_نص": "debian_inspector.debcon.as_formatted_text",
    "ديبيان_ينسبيكتور_ديبكون_اقرأ_نص_ملف": "debian_inspector.debcon.read_text_file",
    "ديبيان_ينسبيكتور_ديبكون_بارس_كونترول_فيلدس": "debian_inspector.debcon.parse_control_fields",
    "ديبيان_ينسبيكتور_ديبكون_جلب_باراجراف_بيانات": "debian_inspector.debcon.get_paragraph_data",
    "ديبيان_ينسبيكتور_ديبكون_جلب_باراجراف_بيانات_فروم_ملف": "debian_inspector.debcon.get_paragraph_data_from_file",
    "ديبيان_ينسبيكتور_ديبكون_جلب_باراجرافس_بيانات": "debian_inspector.debcon.get_paragraphs_data",
    "ديبيان_ينسبيكتور_ديبكون_جلب_باراجرافس_بيانات_فروم_ملف": "debian_inspector.debcon.get_paragraphs_data_from_file",
    "ديبيان_ينسبيكتور_ديبكون_حمّل_كونترول_ملف": "debian_inspector.debcon.load_control_file",
    "ديبيان_ينسبيكتور_ديبكون_ديبيان_822": "debian_inspector.debcon.Debian822",
    "ديبيان_ينسبيكتور_ديبكون_ديبيان_822_إلى_قاموس": "debian_inspector.debcon.Debian822.to_dict",
    "ديبيان_ينسبيكتور_ديبكون_ديبيان_822_دومبس": "debian_inspector.debcon.Debian822.dumps",
    "ديبيان_ينسبيكتور_ديبكون_ديبيان_822_فروم_ملف": "debian_inspector.debcon.Debian822.from_file",
    "ديبيان_ينسبيكتور_ديبكون_ديبيان_822_فروم_نص": "debian_inspector.debcon.Debian822.from_string",
    "ديبيان_ينسبيكتور_ديبكون_ديبيان_822_فرّغ": "debian_inspector.debcon.Debian822.dump",
    "ديبيان_ينسبيكتور_ديبكون_ديسكريبتيون_فيلد": "debian_inspector.debcon.DescriptionField",
    "ديبيان_ينسبيكتور_ديبكون_ديسكريبتيون_فيلد_دومبس": "debian_inspector.debcon.DescriptionField.dumps",
    "ديبيان_ينسبيكتور_ديبكون_ديسكريبتيون_فيلد_فروم_قيمة": "debian_inspector.debcon.DescriptionField.from_value",
    "ديبيان_ينسبيكتور_ديبكون_سباك_سيباراتيد": "debian_inspector.debcon.space_separated",
    "ديبيان_ينسبيكتور_ديبكون_سطر_اند_سباك_سيباراتيد_فيلد": "debian_inspector.debcon.LineAndSpaceSeparatedField",
    "ديبيان_ينسبيكتور_ديبكون_سطر_اند_سباك_سيباراتيد_فيلد_دومبس": "debian_inspector.debcon.LineAndSpaceSeparatedField.dumps",
    "ديبيان_ينسبيكتور_ديبكون_سطر_اند_سباك_سيباراتيد_فيلد_فروم_قيمة": "debian_inspector.debcon.LineAndSpaceSeparatedField.from_value",
    "ديبيان_ينسبيكتور_ديبكون_سطر_سيباراتيد": "debian_inspector.debcon.line_separated",
    "ديبيان_ينسبيكتور_ديبكون_سطر_سيباراتيد_فيلد": "debian_inspector.debcon.LineSeparatedField",
    "ديبيان_ينسبيكتور_ديبكون_سطر_سيباراتيد_فيلد_دومبس": "debian_inspector.debcon.LineSeparatedField.dumps",
    "ديبيان_ينسبيكتور_ديبكون_سطر_سيباراتيد_فيلد_فروم_قيمة": "debian_inspector.debcon.LineSeparatedField.from_value",
    "ديبيان_ينسبيكتور_ديبكون_سينجل_سطر_فيلد": "debian_inspector.debcon.SingleLineField",
    "ديبيان_ينسبيكتور_ديبكون_سينجل_سطر_فيلد_دومبس": "debian_inspector.debcon.SingleLineField.dumps",
    "ديبيان_ينسبيكتور_ديبكون_سينجل_سطر_فيلد_فروم_قيمة": "debian_inspector.debcon.SingleLineField.from_value",
    "ديبيان_ينسبيكتور_ديبكون_فاصلة_سباك_سيباراتيد": "debian_inspector.debcon.comma_space_separated",
    "ديبيان_ينسبيكتور_ديبكون_فاصلة_سيباراتيد": "debian_inspector.debcon.comma_separated",
    "ديبيان_ينسبيكتور_ديبكون_فروم_فورماتيد_أسطر": "debian_inspector.debcon.from_formatted_lines",
    "ديبيان_ينسبيكتور_ديبكون_فروم_فورماتيد_نص": "debian_inspector.debcon.from_formatted_text",
    "ديبيان_ينسبيكتور_ديبكون_فورماتيد_نص_فيلد": "debian_inspector.debcon.FormattedTextField",
    "ديبيان_ينسبيكتور_ديبكون_فورماتيد_نص_فيلد_دومبس": "debian_inspector.debcon.FormattedTextField.dumps",
    "ديبيان_ينسبيكتور_ديبكون_فورماتيد_نص_فيلد_فروم_قيمة": "debian_inspector.debcon.FormattedTextField.from_value",
    "ديبيان_ينسبيكتور_ديبكون_فيلد_ميكسين": "debian_inspector.debcon.FieldMixin",
    "ديبيان_ينسبيكتور_ديبكون_فيلد_ميكسين_اتريب": "debian_inspector.debcon.FieldMixin.attrib",
    "ديبيان_ينسبيكتور_ديبكون_فيلد_ميكسين_دومبس": "debian_inspector.debcon.FieldMixin.dumps",
    "ديبيان_ينسبيكتور_ديبكون_فيلد_ميكسين_فروم_قيمة": "debian_inspector.debcon.FieldMixin.from_value",
    "ديبيان_ينسبيكتور_ديبكون_فيليس_فيلد": "debian_inspector.debcon.FilesField",
    "ديبيان_ينسبيكتور_ديبكون_فيليس_فيلد_دومبس": "debian_inspector.debcon.FilesField.dumps",
    "ديبيان_ينسبيكتور_ديبكون_فيليس_فيلد_فروم_قيمة": "debian_inspector.debcon.FilesField.from_value",
    "ديبيان_ينسبيكتور_ديبكون_قسّم_ين_باراجرافس": "debian_inspector.debcon.split_in_paragraphs",
    "ديبيان_ينسبيكتور_ديبكون_كوليكت_فيليس": "debian_inspector.debcon.collect_files",
    "ديبيان_ينسبيكتور_ديبكون_كوليكت_ملف": "debian_inspector.debcon.collect_file",
    "ديبيان_ينسبيكتور_ديبكون_ملف": "debian_inspector.debcon.File",
    "ديبيان_ينسبيكتور_ديبكون_ملف_فيلد": "debian_inspector.debcon.FileField",
    "ديبيان_ينسبيكتور_ديبكون_ملف_فيلد_دومبس": "debian_inspector.debcon.FileField.dumps",
    "ديبيان_ينسبيكتور_ديبكون_ملف_فيلد_فروم_قيمة": "debian_inspector.debcon.FileField.from_value",
    "ديبيان_ينسبيكتور_ديبكون_مينتينير_فيلد": "debian_inspector.debcon.MaintainerField",
    "ديبيان_ينسبيكتور_ديبكون_مينتينير_فيلد_دومبس": "debian_inspector.debcon.MaintainerField.dumps",
    "ديبيان_ينسبيكتور_ديبكون_مينتينير_فيلد_فروم_قيمة": "debian_inspector.debcon.MaintainerField.from_value",
    "ديبيان_ينسبيكتور_ديبكون_نورماليز_كونترول_فيلد_اسم": "debian_inspector.debcon.normalize_control_field_name",
    "ديبيان_ينسبيكتور_فيرسيون_جلب_ديجيت_بريفيكس": "debian_inspector.version.get_digit_prefix",
    "ديبيان_ينسبيكتور_فيرسيون_جلب_نون_ديجيت_بريفيكس": "debian_inspector.version.get_non_digit_prefix",
    "ديبيان_ينسبيكتور_فيرسيون_فيرسيون": "debian_inspector.version.Version",
    "ديبيان_ينسبيكتور_فيرسيون_فيرسيون_إلى_قاموس": "debian_inspector.version.Version.to_dict",
    "ديبيان_ينسبيكتور_فيرسيون_فيرسيون_صف": "debian_inspector.version.Version.tuple",
    "ديبيان_ينسبيكتور_فيرسيون_فيرسيون_فروم_نص": "debian_inspector.version.Version.from_string",
    "ديبيان_ينسبيكتور_فيرسيون_فيرسيون_كومبار": "debian_inspector.version.Version.compare",
    "ديبيان_ينسبيكتور_فيرسيون_كومبار_سترينجس": "debian_inspector.version.compare_strings",
    "ديبيان_ينسبيكتور_فيرسيون_كومبار_سترينجس_مفتاح": "debian_inspector.version.compare_strings_key",
    "ديبيان_ينسبيكتور_فيرسيون_كومبار_فيرسيون_وبجيكتس": "debian_inspector.version.compare_version_objects",
    "ديبيان_ينسبيكتور_فيرسيون_كومبار_فيرسيونس": "debian_inspector.version.compare_versions",
    "ديبيان_ينسبيكتور_فيرسيون_كومبار_فيرسيونس_مفتاح": "debian_inspector.version.compare_versions_key",
    "ديبيان_ينسبيكتور_فيرسيون_كويرك_فيرسيون": "debian_inspector.version.coerce_version",
    "ديبيان_ينسبيكتور_فيرسيون_يفال_كونسترينت": "debian_inspector.version.eval_constraint",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف": "debian_inspector.copyright.BaseParagraph",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_إلى_قاموس": "debian_inspector.copyright.BaseParagraph.to_dict",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_جلب_أول_آخر_سطر_أرقام": "debian_inspector.copyright.BaseParagraph.get_first_last_line_numbers",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_جلب_فيلد_سطر_أرقام": "debian_inspector.copyright.BaseParagraph.get_field_line_numbers",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_جلب_فيلد_ناميس": "debian_inspector.copyright.BaseParagraph.get_field_names",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_دومبس": "debian_inspector.copyright.BaseParagraph.dumps",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_فروم_فيلدس": "debian_inspector.copyright.BaseParagraph.from_fields",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_فروم_قاموس": "debian_inspector.copyright.BaseParagraph.from_dict",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_هل_يمبتي": "debian_inspector.copyright.BaseParagraph.is_empty",
    "ديبيان_ينسبيكتور_كوبيريغت_أساس_باراجراف_يملك_يكسترا_بيانات": "debian_inspector.copyright.BaseParagraph.has_extra_data",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت": "debian_inspector.copyright.DebianCopyright",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_إلى_قاموس": "debian_inspector.copyright.DebianCopyright.to_dict",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_جلب_هيدير": "debian_inspector.copyright.DebianCopyright.get_header",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_دومبس": "debian_inspector.copyright.DebianCopyright.dumps",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_فروم_فيلدس_جراوبس": "debian_inspector.copyright.DebianCopyright.from_fields_groups",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_فروم_ملف": "debian_inspector.copyright.DebianCopyright.from_file",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_فروم_نص": "debian_inspector.copyright.DebianCopyright.from_text",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_فولد_كونتيجواوس_يمبتي_ليسينس_فولويد_حسب_ونكنون": "debian_inspector.copyright.DebianCopyright.fold_contiguous_empty_license_followed_by_unknown",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_ميرج_كونتيجواوس_ونكنون_باراجرافس": "debian_inspector.copyright.DebianCopyright.merge_contiguous_unknown_paragraphs",
    "ديبيان_ينسبيكتور_كوبيريغت_ديبيان_كوبيريغت_هل_فاليد": "debian_inspector.copyright.DebianCopyright.is_valid",
    "ديبيان_ينسبيكتور_كوبيريغت_كاتش_كل_باراجراف": "debian_inspector.copyright.CatchAllParagraph",
    "ديبيان_ينسبيكتور_كوبيريغت_كاتش_كل_باراجراف_فروم_فيلدس": "debian_inspector.copyright.CatchAllParagraph.from_fields",
    "ديبيان_ينسبيكتور_كوبيريغت_كاتش_كل_باراجراف_هل_فاليد": "debian_inspector.copyright.CatchAllParagraph.is_valid",
    "ديبيان_ينسبيكتور_كوبيريغت_كاتش_كل_باراجراف_هل_كل_ونكنون": "debian_inspector.copyright.CatchAllParagraph.is_all_unknown",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ستاتيمينت_فيلد": "debian_inspector.copyright.CopyrightStatementField",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ستاتيمينت_فيلد_دومبس": "debian_inspector.copyright.CopyrightStatementField.dumps",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ستاتيمينت_فيلد_فروم_قيمة": "debian_inspector.copyright.CopyrightStatementField.from_value",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيلد": "debian_inspector.copyright.CopyrightField",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيلد_دومبس": "debian_inspector.copyright.CopyrightField.dumps",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيلد_فروم_قيمة": "debian_inspector.copyright.CopyrightField.from_value",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيليس_باراجراف": "debian_inspector.copyright.CopyrightFilesParagraph",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيليس_باراجراف_دومبس": "debian_inspector.copyright.CopyrightFilesParagraph.dumps",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيليس_باراجراف_هل_فاليد": "debian_inspector.copyright.CopyrightFilesParagraph.is_valid",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_فيليس_باراجراف_هل_يمبتي": "debian_inspector.copyright.CopyrightFilesParagraph.is_empty",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ليسينس_باراجراف": "debian_inspector.copyright.CopyrightLicenseParagraph",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ليسينس_باراجراف_دومبس": "debian_inspector.copyright.CopyrightLicenseParagraph.dumps",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ليسينس_باراجراف_هل_فاليد": "debian_inspector.copyright.CopyrightLicenseParagraph.is_valid",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_ليسينس_باراجراف_هل_يمبتي": "debian_inspector.copyright.CopyrightLicenseParagraph.is_empty",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_هيدير_باراجراف": "debian_inspector.copyright.CopyrightHeaderParagraph",
    "ديبيان_ينسبيكتور_كوبيريغت_كوبيريغت_هيدير_باراجراف_هل_فاليد": "debian_inspector.copyright.CopyrightHeaderParagraph.is_valid",
    "ديبيان_ينسبيكتور_كوبيريغت_ليسينس_فيلد": "debian_inspector.copyright.LicenseField",
    "ديبيان_ينسبيكتور_كوبيريغت_ليسينس_فيلد_دومبس": "debian_inspector.copyright.LicenseField.dumps",
    "ديبيان_ينسبيكتور_كوبيريغت_ليسينس_فيلد_فروم_قيمة": "debian_inspector.copyright.LicenseField.from_value",
    "ديبيان_ينسبيكتور_كوبيريغت_ليسينس_فيلد_يملك_دوك_ريفيرينك": "debian_inspector.copyright.LicenseField.has_doc_reference",
    "ديبيان_ينسبيكتور_كوبيريغت_مينتينير_فيلد": "debian_inspector.copyright.MaintainerField",
    "ديبيان_ينسبيكتور_كوبيريغت_مينتينير_فيلد_دومبس": "debian_inspector.copyright.MaintainerField.dumps",
    "ديبيان_ينسبيكتور_كوبيريغت_مينتينير_فيلد_فروم_قيمة": "debian_inspector.copyright.MaintainerField.from_value",
    "ديبيان_ينسبيكتور_كوبيريغت_هل_سنة_مدى": "debian_inspector.copyright.is_year_range",
    "ديبيان_ينسبيكتور_كوبيريغت_هل_ماتشين_ريدابل_كوبيريغت": "debian_inspector.copyright.is_machine_readable_copyright",
    "ديبيان_ينسبيكتور_كوفيراج_كوفيراج": "debian_inspector.coverage.Coverage",
    "ديبيان_ينسبيكتور_كوفيراج_كوفيراج_كومبوت": "debian_inspector.coverage.Coverage.compute",
    "ديبيان_ينسبيكتور_كوفيراج_كوفيراج_هل_بيرفيكت": "debian_inspector.coverage.Coverage.is_perfect",
    "ديبيان_ينسبيكتور_كونتينتس_بارس_كونتينتس": "debian_inspector.contents.parse_contents",
    "ديبيان_ينسبيكتور_وتيلس_جد_ديبيان_ارتشيتيكتور": "debian_inspector.utils.find_debian_architecture",
    "ديبيان_ينسبيكتور_ونسيجن_احذف_سيجناتور": "debian_inspector.unsign.remove_signature",
    "ديبيان_ينسبيكتور_ونسيجن_هل_سيجنيد": "debian_inspector.unsign.is_signed",
}

DEBIAN_INSPECTOR_CONSTS = {
    "ديبيان_ينسبيكتور_ديبس_ارتشيتيكتور_ريستريكتيونس_ميساج": "debian_inspector.deps.ARCHITECTURE_RESTRICTIONS_MESSAGE",
}

IMPORT_MODULES = ['debian_inspector', 'debian_inspector.contents', 'debian_inspector.copyright', 'debian_inspector.coverage', 'debian_inspector.deb822', 'debian_inspector.debcon', 'debian_inspector.deps', 'debian_inspector.package', 'debian_inspector.unsign', 'debian_inspector.utils', 'debian_inspector.version']
IMPORT_CHECK = r"(?<![\w.])(?:debian_inspector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEBIAN_INSPECTOR_HELP = [
    "# debian_inspector - مكتبة debian_inspector للغة APL",
]

_DEBIAN_INSPECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _debian_inspector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEBIAN_INSPECTOR_CONSTS:
        return DEBIAN_INSPECTOR_CONSTS[word]
    if word in DEBIAN_INSPECTOR_FUNCS:
        return DEBIAN_INSPECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEBIAN_INSPECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEBIAN_INSPECTOR_TOKEN.sub(_debian_inspector_replace, text)
