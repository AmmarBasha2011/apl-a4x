Last updated: 2026-12-24

# مكتبة a4x للغة APL

مكتبة a4x للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `a4x`.

## التثبيت

```
عمار مكتبة تحميل a4x
```

أو من داخل مشروعك:

```apl
استورد a4x
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `a4x`، فلازم تكون متسطبة:

```
pip install a4x-orchestration
```

## الكلمات اللي بتضيفها

**94 عنصراً عربياً** (الدوال: 77، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ا_4_كس_ورتشيستراتيون_إعداد_A_4_X_ورتشيستراتيون_إعداد` | `a4x.orchestration.config.A4XOrchestrationConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_A_4_X_ورتشيستراتيون_إعداد_أساس` | `a4x.orchestration.config.A4XOrchestrationConfigBase` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_اقرأ_إعداد` | `a4x.orchestration.config.read_config` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_اكتب_إعداد` | `a4x.orchestration.config.write_config` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_انوتاتيون_إعداد` | `a4x.orchestration.config.AnnotationConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_تاسك_إعداد` | `a4x.orchestration.config.TaskConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_ديريكتوري_إعداد` | `a4x.orchestration.config.DirectoryConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_ريساورسيس_W_سلوت_إعداد` | `a4x.orchestration.config.ResourcesWSlotConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_ريساورسيس_إعداد` | `a4x.orchestration.config.ResourcesConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_ستشيدولابل_إعداد` | `a4x.orchestration.config.SchedulableConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_ستشيدولابل_إعداد_فاليدات_ريساورسيس_اند_ريساورسيس_و_سلوت` | `a4x.orchestration.config.SchedulableConfig.validate_resources_and_resources_w_slot` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_سلوت_إعداد` | `a4x.orchestration.config.SlotConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_سيت_إعداد` | `a4x.orchestration.config.SiteConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_سيت_اند_ديريكتوري_إعداد` | `a4x.orchestration.config.SiteAndDirectoryConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_كوماند_إعداد` | `a4x.orchestration.config.CommandConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_كوماند_ارج_وبجيكت_إعداد` | `a4x.orchestration.config.CommandArgObjectConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_ملف_إعداد` | `a4x.orchestration.config.FileConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_إعداد_وركفلو_إعداد` | `a4x.orchestration.config.WorkflowConfig` | دالة |
| `ا_4_كس_ورتشيستراتيون_انوتاتيونس_انوتاتيون_نوع` | `a4x.orchestration.annotations.AnnotationType` | دالة |
| `ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين` | `a4x.orchestration.plugin.Plugin` | دالة |
| `ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_إنشاء_بلوجين_سيتينجس_فور_ا_4_كس_إعداد` | `a4x.orchestration.plugin.Plugin.create_plugin_settings_for_a4x_config` | دالة |
| `ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_جلب_افتراضي_سيت` | `a4x.orchestration.plugin.Plugin.get_default_site` | دالة |
| `ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_جلب_بلوجين_سيتينجس_فروم_وفلو` | `a4x.orchestration.plugin.Plugin.get_plugin_settings_from_wflow` | دالة |
| `ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_كونفيجور` | `a4x.orchestration.plugin.Plugin.configure` | دالة |
| `ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_كونفيجور_بلوجين` | `a4x.orchestration.plugin.Plugin.configure_plugin` | دالة |
| `ا_4_كس_ورتشيستراتيون_بلوجين_بلوجين_يكسيكوت` | `a4x.orchestration.plugin.Plugin.execute` | دالة |
| `ا_4_كس_ورتشيستراتيون_تاسك_تاسك` | `a4x.orchestration.task.Task` | دالة |
| `ا_4_كس_ورتشيستراتيون_تاسك_تاسك_أدرج` | `a4x.orchestration.task.Task.insert` | دالة |
| `ا_4_كس_ورتشيستراتيون_تاسك_تاسك_أضف_اوتبوتس` | `a4x.orchestration.task.Task.add_outputs` | دالة |
| `ا_4_كس_ورتشيستراتيون_تاسك_تاسك_أضف_ينبوتس` | `a4x.orchestration.task.Task.add_inputs` | دالة |
| `ا_4_كس_ورتشيستراتيون_تاسك_تاسك_جلب_اوتبوتس` | `a4x.orchestration.task.Task.get_outputs` | دالة |
| `ا_4_كس_ورتشيستراتيون_تاسك_تاسك_جلب_ينبوتس` | `a4x.orchestration.task.Task.get_inputs` | دالة |
| `ا_4_كس_ورتشيستراتيون_تاسك_تاسك_ضبط_سيت` | `a4x.orchestration.task.Task.set_site` | دالة |
| `ا_4_كس_ورتشيستراتيون_جلب_بلوجين_ناميس` | `a4x.orchestration.get_plugin_names` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_جوبسبيك_سيتينجس` | `a4x.orchestration.resources.JobspecSettings` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_ريساورسيس` | `a4x.orchestration.resources.Resources` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_ريساورسيس_إلى_قاموس` | `a4x.orchestration.resources.Resources.to_dict` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_ريساورسيس_انسخ` | `a4x.orchestration.resources.Resources.copy` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_ستشيدولابل_ورك` | `a4x.orchestration.resources.SchedulableWork` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_ستشيدولابل_ورك_جلب_جوبسبيك_سيتينجس` | `a4x.orchestration.resources.SchedulableWork.get_jobspec_settings` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_ستشيدولابل_ورك_جلب_ريساورسيس` | `a4x.orchestration.resources.SchedulableWork.get_resources` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_ستشيدولابل_ورك_ضبط_ريساورسيس` | `a4x.orchestration.resources.SchedulableWork.set_resources` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_سلوت` | `a4x.orchestration.resources.Slot` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_سلوت_إلى_قاموس` | `a4x.orchestration.resources.Slot.to_dict` | دالة |
| `ا_4_كس_ورتشيستراتيون_ريساورسيس_سلوت_انسخ` | `a4x.orchestration.resources.Slot.copy` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_بيرسيستينسي_نوع` | `a4x.orchestration.site.PersistencyType` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_جلب_افتراضي_سيت` | `a4x.orchestration.site.get_default_site` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_ديريكتوري` | `a4x.orchestration.site.Directory` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_ديريكتوري_جلب_سيت` | `a4x.orchestration.site.Directory.get_site` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير` | `a4x.orchestration.site.Scheduler` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_ستوراج_نوع` | `a4x.orchestration.site.StorageType` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_سيت` | `a4x.orchestration.site.Site` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_سيت_أضف_ديريكتوري` | `a4x.orchestration.site.Site.add_directory` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_سيت_ريسولف_سيت_فيليس` | `a4x.orchestration.site.Site.resolve_site_files` | دالة |
| `ا_4_كس_ورتشيستراتيون_سيت_ضبط_افتراضي_سيت` | `a4x.orchestration.site.set_default_site` | دالة |
| `ا_4_كس_ورتشيستراتيون_كوماند_كوماند` | `a4x.orchestration.command.Command` | دالة |
| `ا_4_كس_ورتشيستراتيون_كوماند_كوماند_جينيرات_باراليل_لاونتش` | `a4x.orchestration.command.Command.generate_parallel_launch` | دالة |
| `ا_4_كس_ورتشيستراتيون_كونفيرت_إلى_بلوجين` | `a4x.orchestration.convert_to_plugin` | دالة |
| `ا_4_كس_ورتشيستراتيون_ملف_ملف` | `a4x.orchestration.file.File` | دالة |
| `ا_4_كس_ورتشيستراتيون_ملف_ملف_ريسولف` | `a4x.orchestration.file.File.resolve` | دالة |
| `ا_4_كس_ورتشيستراتيون_ملف_ملف_ضبط_ديريكتوري` | `a4x.orchestration.file.File.set_directory` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_برينت_وركفلو_معلومات` | `a4x.orchestration.workflow.print_workflow_info` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو` | `a4x.orchestration.workflow.Workflow` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_تاسك` | `a4x.orchestration.workflow.Workflow.add_task` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_تاسكس` | `a4x.orchestration.workflow.Workflow.add_tasks` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_ديبيندينسي` | `a4x.orchestration.workflow.Workflow.add_dependency` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_سيت` | `a4x.orchestration.workflow.Workflow.add_site` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_سيتيس` | `a4x.orchestration.workflow.Workflow.add_sites` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_أضف_يدج` | `a4x.orchestration.workflow.Workflow.add_edge` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_إلى_إعداد` | `a4x.orchestration.workflow.Workflow.to_config` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_جلب_تاسك_حسب_اسم` | `a4x.orchestration.workflow.Workflow.get_task_by_name` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_جلب_تاسكس_ين_بفس_وردير` | `a4x.orchestration.workflow.Workflow.get_tasks_in_bfs_order` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_جلب_تاسكس_ين_توبولوجيكال_وردير` | `a4x.orchestration.workflow.Workflow.get_tasks_in_topological_order` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_جينيرات_ديبيندينسيس_فروم_تاسك_ينبوتس_اوتبوتس` | `a4x.orchestration.workflow.Workflow.generate_dependencies_from_task_inputs_outputs` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_ريسولف` | `a4x.orchestration.workflow.Workflow.resolve` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_فروم_إعداد` | `a4x.orchestration.workflow.Workflow.from_config` | دالة |
| `ا_4_كس_ورتشيستراتيون_وركفلو_وركفلو_كونفيرت` | `a4x.orchestration.workflow.Workflow.convert` | دالة |
| `ا_4_كس_ورتشيستراتيون_TYPE_تشيكينج` | `a4x.orchestration.TYPE_CHECKING` | ثابت |
| `ا_4_كس_ورتشيستراتيون_بلوجين_TYPE_تشيكينج` | `a4x.orchestration.plugin.TYPE_CHECKING` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_TYPE_تشيكينج` | `a4x.orchestration.site.TYPE_CHECKING` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_بيرسيستينسي_نوع_بيرسيستينت` | `a4x.orchestration.site.PersistencyType.PERSISTENT` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_بيرسيستينسي_نوع_سكراتش` | `a4x.orchestration.site.PersistencyType.SCRATCH` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_بيرسيستينسي_نوع_ونكنون` | `a4x.orchestration.site.PersistencyType.UNKNOWN` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_FLUX` | `a4x.orchestration.site.Scheduler.FLUX` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_LSF` | `a4x.orchestration.site.Scheduler.LSF` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_PBS` | `a4x.orchestration.site.Scheduler.PBS` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_SGE` | `a4x.orchestration.site.Scheduler.SGE` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_SLURM` | `a4x.orchestration.site.Scheduler.SLURM` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_كوندور` | `a4x.orchestration.site.Scheduler.CONDOR` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستشيدولير_ونكنون` | `a4x.orchestration.site.Scheduler.UNKNOWN` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستوراج_نوع_LOCAL` | `a4x.orchestration.site.StorageType.LOCAL` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستوراج_نوع_شاريد` | `a4x.orchestration.site.StorageType.SHARED` | ثابت |
| `ا_4_كس_ورتشيستراتيون_سيت_ستوراج_نوع_ونكنون` | `a4x.orchestration.site.StorageType.UNKNOWN` | ثابت |
| `ا_4_كس_ورتشيستراتيون_وركفلو_TYPE_تشيكينج` | `a4x.orchestration.workflow.TYPE_CHECKING` | ثابت |
