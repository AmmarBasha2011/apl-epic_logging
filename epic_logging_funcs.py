"""مولّد تلقائياً — مكتبة epic_logging لـ APL.

مكتبة epic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية epic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EPIC_LOGGING_FUNCS = {
    "يبيك_تسجيل_لوجريجاتور_كويوي_ليك": "epic.logging.logregator.QueueLike",
    "يبيك_تسجيل_لوجريجاتور_كويوي_ليك_بوت": "epic.logging.logregator.QueueLike.put",
    "يبيك_تسجيل_لوجريجاتور_لوجتور": "epic.logging.logregator.Logtor",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور": "epic.logging.logregator.Logregator",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_إيقاف": "epic.logging.logregator.Logregator.stop",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_بدء": "epic.logging.logregator.Logregator.start",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_بروسيس": "epic.logging.logregator.LogregatorProcess",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_بروسيس_شغّل": "epic.logging.logregator.LogregatorProcess.run",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_هاندلير": "epic.logging.logregator.LogregatorHandler",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_هاندلير_مارك_اس_هاندليد": "epic.logging.logregator.LogregatorHandler.mark_as_handled",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_هاندلير_هل_هاندليد": "epic.logging.logregator.LogregatorHandler.is_handled",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_هاندلير_ونينستال": "epic.logging.logregator.LogregatorHandler.uninstall",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_هاندلير_يميت": "epic.logging.logregator.LogregatorHandler.emit",
    "يبيك_تسجيل_لوجريجاتور_لوجريجاتور_هاندلير_ينستال": "epic.logging.logregator.LogregatorHandler.install",
    "يبيك_تسجيل_لوجير_جلب_كونسول_لوجير": "epic.logging.logger.get_console_logger",
    "يبيك_تسجيل_لوجير_جلب_لوجير": "epic.logging.logger.get_logger",
    "يبيك_تسجيل_لوجير_جلب_ملف_اند_كونسول_لوجير": "epic.logging.logger.get_file_and_console_logger",
    "يبيك_تسجيل_لوجير_جلب_ملف_لوجير": "epic.logging.logger.get_file_logger",
    "يبيك_تسجيل_لوجير_كلاس_لوجير": "epic.logging.logger.ClassLogger",
    "يبيك_كومون_اسيرتيون_اسيرت_أنواع": "epic.common.assertion.assert_types",
    "يبيك_كومون_اسيرتيون_اسيرت_نوع": "epic.common.assertion.assert_type",
    "يبيك_كومون_باثجينيراليزير_جوجل_كلاود_ستوراج_مسار": "epic.common.pathgeneralizer.GoogleCloudStoragePath",
    "يبيك_كومون_باثجينيراليزير_جوجل_كلاود_ستوراج_مسار_افتح": "epic.common.pathgeneralizer.GoogleCloudStoragePath.open",
    "يبيك_كومون_باثجينيراليزير_جوجل_كلاود_ستوراج_مسار_اقرأ": "epic.common.pathgeneralizer.GoogleCloudStoragePath.read",
    "يبيك_كومون_باثجينيراليزير_جوجل_كلاود_ستوراج_مسار_اكتب": "epic.common.pathgeneralizer.GoogleCloudStoragePath.write",
    "يبيك_كومون_باثجينيراليزير_جوجل_كلاود_ستوراج_مسار_انسخ_إلى": "epic.common.pathgeneralizer.GoogleCloudStoragePath.copy_to",
    "يبيك_كومون_باثجينيراليزير_جوجل_كلاود_ستوراج_مسار_انسخ_فروم": "epic.common.pathgeneralizer.GoogleCloudStoragePath.copy_from",
    "يبيك_كومون_باثجينيراليزير_جوجل_كلاود_ستوراج_مسار_يكسيستس": "epic.common.pathgeneralizer.GoogleCloudStoragePath.exists",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير": "epic.common.pathgeneralizer.PathGeneralizer",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_افتح": "epic.common.pathgeneralizer.PathGeneralizer.open",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_اقرأ": "epic.common.pathgeneralizer.PathGeneralizer.read",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_اقرأ_اكتب_بروكسي": "epic.common.pathgeneralizer.PathGeneralizer.read_write_proxy",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_اقرأ_بروكسي": "epic.common.pathgeneralizer.PathGeneralizer.read_proxy",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_اكتب": "epic.common.pathgeneralizer.PathGeneralizer.write",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_اكتب_بروكسي": "epic.common.pathgeneralizer.PathGeneralizer.write_proxy",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_انسخ_إلى": "epic.common.pathgeneralizer.PathGeneralizer.copy_to",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_انسخ_فروم": "epic.common.pathgeneralizer.PathGeneralizer.copy_from",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_ريجيستير": "epic.common.pathgeneralizer.PathGeneralizer.register",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_فروم_مسار": "epic.common.pathgeneralizer.PathGeneralizer.from_path",
    "يبيك_كومون_باثجينيراليزير_مسار_جينيراليزير_يكسيستس": "epic.common.pathgeneralizer.PathGeneralizer.exists",
    "يبيك_كومون_باثجينيراليزير_ملف_سيستيم_مسار": "epic.common.pathgeneralizer.FileSystemPath",
    "يبيك_كومون_باثجينيراليزير_ملف_سيستيم_مسار_افتح": "epic.common.pathgeneralizer.FileSystemPath.open",
    "يبيك_كومون_باثجينيراليزير_ملف_سيستيم_مسار_انسخ_إلى": "epic.common.pathgeneralizer.FileSystemPath.copy_to",
    "يبيك_كومون_باثجينيراليزير_ملف_سيستيم_مسار_انسخ_فروم": "epic.common.pathgeneralizer.FileSystemPath.copy_from",
    "يبيك_كومون_باثجينيراليزير_ملف_سيستيم_مسار_يكسيستس": "epic.common.pathgeneralizer.FileSystemPath.exists",
    "يبيك_كومون_جينيرال_إلى_بايتات": "epic.common.general.to_bytes",
    "يبيك_كومون_جينيرال_إلى_رقم": "epic.common.general.to_number",
    "يبيك_كومون_جينيرال_إلى_قائمة": "epic.common.general.to_list",
    "يبيك_كومون_جينيرال_إلى_يتيرابل": "epic.common.general.to_iterable",
    "يبيك_كومون_جينيرال_باس_لاشيء": "epic.common.general.pass_none",
    "يبيك_كومون_جينيرال_جلب_سينجل": "epic.common.general.get_single",
    "يبيك_كومون_جينيرال_كلاسبروبيرتي": "epic.common.general.classproperty",
    "يبيك_كومون_جينيرال_كوليسك": "epic.common.general.coalesce",
    "يبيك_كومون_جينيرال_هاش_كونتينت": "epic.common.general.hash_content",
    "يبيك_كومون_جينيرال_هل_يتيرابل": "epic.common.general.is_iterable",
    "يبيك_كومون_جينيرال_هومان_ريدابل": "epic.common.general.human_readable",
    "يبيك_كومون_جينيرال_ينديكسير_قاموس": "epic.common.general.indexer_dict",
    "يبيك_كومون_فلو_براجما_ونك": "epic.common.flow.pragma_once",
    "يبيك_كومون_فلو_تشيك": "epic.common.flow.check",
    "يبيك_كومون_فلو_كلون_اند_ابلي": "epic.common.flow.clone_and_apply",
    "يبيك_كومون_كويوي_يتيرابل_كويوي": "epic.common.queue.IterableQueue",
    "يبيك_كومون_كويوي_يتيرابل_كويوي_بوت": "epic.common.queue.IterableQueue.put",
    "يبيك_كومون_كويوي_يتيرابل_كويوي_نو_مور_ينبوت": "epic.common.queue.IterableQueue.no_more_input",
    "يبيك_كومون_نيستيديكت_سطّح_قاموس": "epic.common.nesteddict.flatten_dict",
    "يبيك_كومون_نيستيديكت_قاموس_جلب_أي_نيستيد": "epic.common.nesteddict.dict_get_any_nested",
    "يبيك_كومون_نيستيديكت_قاموس_جلب_نيستيد": "epic.common.nesteddict.dict_get_nested",
    "يبيك_كومون_نيستيديكت_قاموس_ديل_نيستيد": "epic.common.nesteddict.dict_del_nested",
    "يبيك_كومون_نيستيديكت_والك_قاموس": "epic.common.nesteddict.walk_dict",
    "يبيك_كومون_وقت_إلى_تاريخ_ووقت": "epic.common.time.to_datetime",
    "يبيك_كومون_وقت_إلى_يبوتش_وقت": "epic.common.time.to_epoch_time",
    "يبيك_كومون_وقت_تيميد": "epic.common.time.timed",
    "يبيك_كومون_وقت_تيمير": "epic.common.time.Timer",
    "يبيك_كومون_وقت_مهلة_يف_بوسيبل": "epic.common.time.timeout_if_possible",
    "يبيك_كومون_وقت_وقت_تراكير": "epic.common.time.TimeTracker",
    "يبيك_كومون_وقت_وقت_تراكير_تراكير": "epic.common.time.TimeTracker.tracker",
    "يبيك_كومون_يتيراتيون_استهلك": "epic.common.iteration.consume",
    "يبيك_كومون_يتيراتيون_باتشيس": "epic.common.iteration.batches",
    "يبيك_كومون_يتيراتيون_باتشيس_لول": "epic.common.iteration.batches_lol",
    "يبيك_كومون_يتيراتيون_ريدوك_ويث_افتراضي": "epic.common.iteration.reduce_with_default",
    "يبيك_كومون_يتيراتيون_سيزيد_يتيرابل": "epic.common.iteration.SizedIterable",
    "يبيك_كومون_يتيراتيون_طبّق_ويث_إعادة_محاولة": "epic.common.iteration.map_with_retry",
    "يبيك_كومون_يتيراتيون_عشوائي_عينة": "epic.common.iteration.random_sample",
    "يبيك_كومون_يتيراتيون_فريد": "epic.common.iteration.unique",
    "يبيك_كومون_يتيراتيون_ميب_سيزيد_تكرار": "epic.common.iteration.maybe_sized_iter",
    "يبيك_كومون_يمبورتجوارد_يمبورت_جوارد": "epic.common.importguard.ImportGuard",
    "يبيك_كومون_يمبورتجوارد_يمبورت_جوارد_خطأ": "epic.common.importguard.ImportGuardError",
    "يبيك_كومون_ينسبيكتيون_فولنام": "epic.common.inspection.fullname",
    "يبيك_كومون_ينسبيكتيون_فولنام_2_وبج": "epic.common.inspection.fullname2obj",
    "يبيك_كومون_ينسبيكتيون_هل_لامبدا_فونكتيون": "epic.common.inspection.is_lambda_function",
    "يبيك_كومون_يو_بدومب": "epic.common.io.pdump",
    "يبيك_كومون_يو_بلود": "epic.common.io.pload",
    "يبيك_كومون_يو_جدومب": "epic.common.io.jdump",
    "يبيك_كومون_يو_جلود": "epic.common.io.jload",
    "يبيك_كومون_يو_ريدف": "epic.common.io.readf",
    "يبيك_كومون_يو_وريتيف": "epic.common.io.writef",
    "يبيك_كومون_يو_ويث_تيمب_ملف": "epic.common.io.with_temp_file",
    "يبيك_كومون_يو_يتيرلينيس": "epic.common.io.iterlines",
    "يبيك_كومون_يو_يكسيكفيل": "epic.common.io.execfile",
}

EPIC_LOGGING_CONSTS = {
}

IMPORT_MODULES = ['epic', 'epic.common.assertion', 'epic.common.flow', 'epic.common.general', 'epic.common.importguard', 'epic.common.inspection', 'epic.common.io', 'epic.common.iteration', 'epic.common.nesteddict', 'epic.common.pathgeneralizer', 'epic.common.queue', 'epic.common.time', 'epic.logging.logger', 'epic.logging.logregator']
IMPORT_CHECK = r"(?<![\w.])(?:epic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EPIC_LOGGING_HELP = [
    "# epic_logging - مكتبة epic للغة APL",
]

_EPIC_LOGGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _epic_logging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EPIC_LOGGING_CONSTS:
        return EPIC_LOGGING_CONSTS[word]
    if word in EPIC_LOGGING_FUNCS:
        return EPIC_LOGGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EPIC_LOGGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EPIC_LOGGING_TOKEN.sub(_epic_logging_replace, text)
