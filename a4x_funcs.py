"""مولّد تلقائياً — مكتبة a4x لـ APL.

مكتبة a4x للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية a4x، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

A4X_FUNCS = {
    "ا_4_كس_ورتشيستراتيون_إعداد_A_4_X_ورتشيستراتيون_إعداد": "a4x.orchestration.config.A4XOrchestrationConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_A_4_X_ورتشيستراتيون_إعداد_أساس": "a4x.orchestration.config.A4XOrchestrationConfigBase",
    "ا_4_كس_ورتشيستراتيون_إعداد_اقرأ_إعداد": "a4x.orchestration.config.read_config",
    "ا_4_كس_ورتشيستراتيون_إعداد_اكتب_إعداد": "a4x.orchestration.config.write_config",
    "ا_4_كس_ورتشيستراتيون_إعداد_انوتاتيون_إعداد": "a4x.orchestration.config.AnnotationConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_تاسك_إعداد": "a4x.orchestration.config.TaskConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_ديريكتوري_إعداد": "a4x.orchestration.config.DirectoryConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_ريساورسيس_W_سلوت_إعداد": "a4x.orchestration.config.ResourcesWSlotConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_ريساورسيس_إعداد": "a4x.orchestration.config.ResourcesConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_ستشيدولابل_إعداد": "a4x.orchestration.config.SchedulableConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_ستشيدولابل_إعداد_فاليدات_ريساورسيس_اند_ريساورسيس_و_سلوت": "a4x.orchestration.config.SchedulableConfig.validate_resources_and_resources_w_slot",
    "ا_4_كس_ورتشيستراتيون_إعداد_سلوت_إعداد": "a4x.orchestration.config.SlotConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_سيت_إعداد": "a4x.orchestration.config.SiteConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_سيت_اند_ديريكتوري_إعداد": "a4x.orchestration.config.SiteAndDirectoryConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_كوماند_إعداد": "a4x.orchestration.config.CommandConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_كوماند_ارج_وبجيكت_إعداد": "a4x.orchestration.config.CommandArgObjectConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_ملف_إعداد": "a4x.orchestration.config.FileConfig",
    "ا_4_كس_ورتشيستراتيون_إعداد_وركفلو_إعداد": "a4x.orchestration.config.WorkflowConfig",
    "ا_4_كس_ورتشيستراتيون_انوتاتيونس_انوتاتيون_نوع": "a4x.orchestration.annotations.AnnotationType",
    "ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين": "a4x.orchestration.plugin.Plugin",
    "ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_إنشاء_بلوجين_سيتينجس_فور_ا_4_كس_إعداد": "a4x.orchestration.plugin.Plugin.create_plugin_settings_for_a4x_config",
    "ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_جلب_افتراضي_سيت": "a4x.orchestration.plugin.Plugin.get_default_site",
    "ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_جلب_بلوجين_سيتينجس_فروم_وفلو": "a4x.orchestration.plugin.Plugin.get_plugin_settings_from_wflow",
    "ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_كونفيجور": "a4x.orchestration.plugin.Plugin.configure",
    "ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_كونفيجور_بلوجين": "a4x.orchestration.plugin.Plugin.configure_plugin",
    "ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_يكسيكوت": "a4x.orchestration.plugin.Plugin.execute",
    "ا_4_كس_ورتشيستراتيون_تاسك_تاسك": "a4x.orchestration.task.Task",
    "ا_4_كس_ورتشيستراتيون_تاسك_تاسك_أدرج": "a4x.orchestration.task.Task.insert",
    "ا_4_كس_ورتشيستراتيون_تاسك_تاسك_أضف_اوتبوتس": "a4x.orchestration.task.Task.add_outputs",
    "ا_4_كس_ورتشيستراتيون_تاسك_تاسك_أضف_ينبوتس": "a4x.orchestration.task.Task.add_inputs",
    "ا_4_كس_ورتشيستراتيون_تاسك_تاسك_جلب_اوتبوتس": "a4x.orchestration.task.Task.get_outputs",
    "ا_4_كس_ورتشيستراتيون_تاسك_تاسك_جلب_ينبوتس": "a4x.orchestration.task.Task.get_inputs",
    "ا_4_كس_ورتشيستراتيون_تاسك_تاسك_ضبط_سيت": "a4x.orchestration.task.Task.set_site",
    "ا_4_كس_ورتشيستراتيون_جلب_بلوجين_ناميس": "a4x.orchestration.get_plugin_names",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_جوبسبيك_سيتينجس": "a4x.orchestration.resources.JobspecSettings",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_ريساورسيس": "a4x.orchestration.resources.Resources",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_ريساورسيس_إلى_قاموس": "a4x.orchestration.resources.Resources.to_dict",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_ريساورسيس_انسخ": "a4x.orchestration.resources.Resources.copy",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_ستشيدولابل_ورك": "a4x.orchestration.resources.SchedulableWork",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_ستشيدولابل_ورك_جلب_جوبسبيك_سيتينجس": "a4x.orchestration.resources.SchedulableWork.get_jobspec_settings",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_ستشيدولابل_ورك_جلب_ريساورسيس": "a4x.orchestration.resources.SchedulableWork.get_resources",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_ستشيدولابل_ورك_ضبط_ريساورسيس": "a4x.orchestration.resources.SchedulableWork.set_resources",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_سلوت": "a4x.orchestration.resources.Slot",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_سلوت_إلى_قاموس": "a4x.orchestration.resources.Slot.to_dict",
    "ا_4_كس_ورتشيستراتيون_ريساورسيس_سلوت_انسخ": "a4x.orchestration.resources.Slot.copy",
    "ا_4_كس_ورتشيستراتيون_سيت_بيرسيستينسي_نوع": "a4x.orchestration.site.PersistencyType",
    "ا_4_كس_ورتشيستراتيون_سيت_جلب_افتراضي_سيت": "a4x.orchestration.site.get_default_site",
    "ا_4_كس_ورتشيستراتيون_سيت_ديريكتوري": "a4x.orchestration.site.Directory",
    "ا_4_كس_ورتشيستراتيون_سيت_ديريكتوري_جلب_سيت": "a4x.orchestration.site.Directory.get_site",
    "ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير": "a4x.orchestration.site.Scheduler",
    "ا_4_كس_ورتشيستراتيون_سيت_ستوراج_نوع": "a4x.orchestration.site.StorageType",
    "ا_4_كس_ورتشيستراتيون_سيت_سيت": "a4x.orchestration.site.Site",
    "ا_4_كس_ورتشيستراتيون_سيت_سيت_أضف_ديريكتوري": "a4x.orchestration.site.Site.add_directory",
    "ا_4_كس_ورتشيستراتيون_سيت_سيت_ريسولف_سيت_فيليس": "a4x.orchestration.site.Site.resolve_site_files",
    "ا_4_كس_ورتشيستراتيون_سيت_ضبط_افتراضي_سيت": "a4x.orchestration.site.set_default_site",
    "ا_4_كس_ورتشيستراتيون_كوماند_كوماند": "a4x.orchestration.command.Command",
    "ا_4_كس_ورتشيستراتيون_كوماند_كوماند_جينيرات_باراليل_لاونتش": "a4x.orchestration.command.Command.generate_parallel_launch",
    "ا_4_كس_ورتشيستراتيون_كونفيرت_إلى_بلوجين": "a4x.orchestration.convert_to_plugin",
    "ا_4_كس_ورتشيستراتيون_ملف_ملف": "a4x.orchestration.file.File",
    "ا_4_كس_ورتشيستراتيون_ملف_ملف_ريسولف": "a4x.orchestration.file.File.resolve",
    "ا_4_كس_ورتشيستراتيون_ملف_ملف_ضبط_ديريكتوري": "a4x.orchestration.file.File.set_directory",
    "ا_4_كس_ورتشيستراتيون_وركفلو_برينت_وركفلو_معلومات": "a4x.orchestration.workflow.print_workflow_info",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو": "a4x.orchestration.workflow.Workflow",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_تاسك": "a4x.orchestration.workflow.Workflow.add_task",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_تاسكس": "a4x.orchestration.workflow.Workflow.add_tasks",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_ديبيندينسي": "a4x.orchestration.workflow.Workflow.add_dependency",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_سيت": "a4x.orchestration.workflow.Workflow.add_site",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_سيتيس": "a4x.orchestration.workflow.Workflow.add_sites",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_يدج": "a4x.orchestration.workflow.Workflow.add_edge",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_إلى_إعداد": "a4x.orchestration.workflow.Workflow.to_config",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_جلب_تاسك_حسب_اسم": "a4x.orchestration.workflow.Workflow.get_task_by_name",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_جلب_تاسكس_ين_بفس_وردير": "a4x.orchestration.workflow.Workflow.get_tasks_in_bfs_order",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_جلب_تاسكس_ين_توبولوجيكال_وردير": "a4x.orchestration.workflow.Workflow.get_tasks_in_topological_order",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_جينيرات_ديبيندينسيس_فروم_تاسك_ينبوتس_اوتبوتس": "a4x.orchestration.workflow.Workflow.generate_dependencies_from_task_inputs_outputs",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_ريسولف": "a4x.orchestration.workflow.Workflow.resolve",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_فروم_إعداد": "a4x.orchestration.workflow.Workflow.from_config",
    "ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_كونفيرت": "a4x.orchestration.workflow.Workflow.convert",
}

A4X_CONSTS = {
    "ا_4_كس_ورتشيستراتيون_TYPE_تشيكينج": "a4x.orchestration.TYPE_CHECKING",
    "ا_4_كس_ورتشيستراتيون_بلوجين_TYPE_تشيكينج": "a4x.orchestration.plugin.TYPE_CHECKING",
    "ا_4_كس_ورتشيستراتيون_سيت_TYPE_تشيكينج": "a4x.orchestration.site.TYPE_CHECKING",
    "ا_4_كس_ورتشيستراتيون_سيت_بيرسيستينسي_نوع_بيرسيستينت": "a4x.orchestration.site.PersistencyType.PERSISTENT",
    "ا_4_كس_ورتشيستراتيون_سيت_بيرسيستينسي_نوع_سكراتش": "a4x.orchestration.site.PersistencyType.SCRATCH",
    "ا_4_كس_ورتشيستراتيون_سيت_بيرسيستينسي_نوع_ونكنون": "a4x.orchestration.site.PersistencyType.UNKNOWN",
    "ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_FLUX": "a4x.orchestration.site.Scheduler.FLUX",
    "ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_LSF": "a4x.orchestration.site.Scheduler.LSF",
    "ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_PBS": "a4x.orchestration.site.Scheduler.PBS",
    "ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_SGE": "a4x.orchestration.site.Scheduler.SGE",
    "ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_SLURM": "a4x.orchestration.site.Scheduler.SLURM",
    "ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_كوندور": "a4x.orchestration.site.Scheduler.CONDOR",
    "ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_ونكنون": "a4x.orchestration.site.Scheduler.UNKNOWN",
    "ا_4_كس_ورتشيستراتيون_سيت_ستوراج_نوع_LOCAL": "a4x.orchestration.site.StorageType.LOCAL",
    "ا_4_كس_ورتشيستراتيون_سيت_ستوراج_نوع_شاريد": "a4x.orchestration.site.StorageType.SHARED",
    "ا_4_كس_ورتشيستراتيون_سيت_ستوراج_نوع_ونكنون": "a4x.orchestration.site.StorageType.UNKNOWN",
    "ا_4_كس_ورتشيستراتيون_وركفلو_TYPE_تشيكينج": "a4x.orchestration.workflow.TYPE_CHECKING",
}

IMPORT_MODULES = ['a4x', 'a4x.orchestration', 'a4x.orchestration.annotations', 'a4x.orchestration.command', 'a4x.orchestration.config', 'a4x.orchestration.file', 'a4x.orchestration.plugin', 'a4x.orchestration.resources', 'a4x.orchestration.site', 'a4x.orchestration.task', 'a4x.orchestration.workflow']
IMPORT_CHECK = r"(?<![\w.])(?:a4x)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

A4X_HELP = [
    "# a4x - مكتبة a4x للغة APL",
]

_A4X_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _a4x_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in A4X_CONSTS:
        return A4X_CONSTS[word]
    if word in A4X_FUNCS:
        return A4X_FUNCS[word] + (open_paren or "")
    return match.group(0)


def A4X_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _A4X_TOKEN.sub(_a4x_replace, text)
