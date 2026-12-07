# مكتبة esbonio للغة APL

مكتبة esbonio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `esbonio`.

## التثبيت

```
عمار مكتبة تحميل esbonio
```

أو من داخل مشروعك:

```apl
استورد esbonio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `esbonio`، فلازم تكون متسطبة:

```
pip install esbonio
```

## الكلمات اللي بتضيفها

**102 عنصراً عربياً** (الدوال: 100، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسبونيو_سفينكس_اجينت_أنواع_إنشاء_ابليكاتيون_بارامس` | `esbonio.sphinx_agent.types.CreateApplicationParams` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_إنشاء_ابليكاتيون_ريسبونس` | `esbonio.sphinx_agent.types.CreateApplicationResponse` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_إنشاء_ابليكاتيون_ريكويست` | `esbonio.sphinx_agent.types.CreateApplicationRequest` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_بروجريس_بارامس` | `esbonio.sphinx_agent.types.ProgressParams` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_بروجريس_ميساج` | `esbonio.sphinx_agent.types.ProgressMessage` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_بويلد_بارامس` | `esbonio.sphinx_agent.types.BuildParams` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_بويلد_ريسبونس` | `esbonio.sphinx_agent.types.BuildResponse` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_بويلد_ريكويست` | `esbonio.sphinx_agent.types.BuildRequest` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_بويلد_نتيجة` | `esbonio.sphinx_agent.types.BuildResult` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_ديريكتيفيس_ديريكتيف` | `esbonio.sphinx_agent.types.directives.Directive` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_ديريكتيفيس_ديريكتيف_إلى_دب` | `esbonio.sphinx_agent.types.directives.Directive.to_db` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_ديريكتيفيس_ديريكتيف_فروم_دب` | `esbonio.sphinx_agent.types.directives.Directive.from_db` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_روليس_رول` | `esbonio.sphinx_agent.types.roles.Role` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_روليس_رول_إلى_دب` | `esbonio.sphinx_agent.types.roles.Role.to_db` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_روليس_رول_فروم_دب` | `esbonio.sphinx_agent.types.roles.Role.from_db` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_سجل_ميساج` | `esbonio.sphinx_agent.types.LogMessage` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_سجل_ميساج_بارامس` | `esbonio.sphinx_agent.types.LogMessageParams` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_سفينكس_معلومات` | `esbonio.sphinx_agent.types.SphinxInfo` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_لسب_بوسيتيون` | `esbonio.sphinx_agent.types.lsp.Position` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_لسب_دياجنوستيك` | `esbonio.sphinx_agent.types.lsp.Diagnostic` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_لسب_دياجنوستيك_سيفيريتي` | `esbonio.sphinx_agent.types.lsp.DiagnosticSeverity` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_لسب_لوكاتيون` | `esbonio.sphinx_agent.types.lsp.Location` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_لسب_مدى` | `esbonio.sphinx_agent.types.lsp.Range` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_وري` | `esbonio.sphinx_agent.types.uri.Uri` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_وري_إنشاء` | `esbonio.sphinx_agent.types.uri.Uri.create` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_وري_اربط` | `esbonio.sphinx_agent.types.uri.Uri.join` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_وري_اس_فس_مسار` | `esbonio.sphinx_agent.types.uri.Uri.as_fs_path` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_وري_اس_نص` | `esbonio.sphinx_agent.types.uri.Uri.as_string` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_وري_بارس` | `esbonio.sphinx_agent.types.uri.Uri.parse` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_وري_ريسولف` | `esbonio.sphinx_agent.types.uri.Uri.resolve` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_وري_فور_ملف` | `esbonio.sphinx_agent.types.uri.Uri.for_file` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_وري_وهير` | `esbonio.sphinx_agent.types.uri.Uri.where` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_يكسيت_نوتيفيكاتيون` | `esbonio.sphinx_agent.types.ExitNotification` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_ينيتياليز_بارامس` | `esbonio.sphinx_agent.types.InitializeParams` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_ينيتياليز_ريسبونس` | `esbonio.sphinx_agent.types.InitializeResponse` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_ينيتياليز_ريكويست` | `esbonio.sphinx_agent.types.InitializeRequest` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_ينيتياليز_نتيجة` | `esbonio.sphinx_agent.types.InitializeResult` | دالة |
| `يسبونيو_سفينكس_اجينت_داتاباس_داتاباس` | `esbonio.sphinx_agent.database.Database` | دالة |
| `يسبونيو_سفينكس_اجينت_داتاباس_داتاباس_أدرج_قيم` | `esbonio.sphinx_agent.database.Database.insert_values` | دالة |
| `يسبونيو_سفينكس_اجينت_داتاباس_داتاباس_امسح_تابل` | `esbonio.sphinx_agent.database.Database.clear_table` | دالة |
| `يسبونيو_سفينكس_اجينت_داتاباس_داتاباس_ينسور_تابل` | `esbonio.sphinx_agent.database.Database.ensure_table` | دالة |
| `يسبونيو_سيرفير_سيرفير_LS_بروتوكول` | `esbonio.server.server.LSProtocol` | دالة |
| `يسبونيو_سيرفير_سيرفير_دياجنوستيك_قائمة` | `esbonio.server.server.DiagnosticList` | دالة |
| `يسبونيو_سيرفير_سيرفير_دياجنوستيك_قائمة_ألحق` | `esbonio.server.server.DiagnosticList.append` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير` | `esbonio.server.server.EsbonioLanguageServer` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_أضف_دياجنوستيكس` | `esbonio.server.server.EsbonioLanguageServer.add_diagnostics` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_أضف_فيتور` | `esbonio.server.server.EsbonioLanguageServer.add_feature` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_امسح_دياجنوستيكس` | `esbonio.server.server.EsbonioLanguageServer.clear_diagnostics` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_تزامن_دياجنوستيكس` | `esbonio.server.server.EsbonioLanguageServer.sync_diagnostics` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_جلب_فيتور` | `esbonio.server.server.EsbonioLanguageServer.get_feature` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_جلب_لانجواج_عند` | `esbonio.server.server.EsbonioLanguageServer.get_language_at` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_حمّل_يكستينسيون` | `esbonio.server.server.EsbonioLanguageServer.load_extension` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_شغّل_تاسك` | `esbonio.server.server.EsbonioLanguageServer.run_task` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_ضبط_دياجنوستيكس` | `esbonio.server.server.EsbonioLanguageServer.set_diagnostics` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_لسب_شوتدون` | `esbonio.server.server.EsbonioLanguageServer.lsp_shutdown` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_ينيتياليز` | `esbonio.server.server.EsbonioLanguageServer.initialize` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_ينيتياليزيد` | `esbonio.server.server.EsbonioLanguageServer.initialized` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك` | `esbonio.server.server.EsbonioWorkspace` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك_احذف_نص_دوكومينت` | `esbonio.server.server.EsbonioWorkspace.remove_text_document` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك_بوت_نص_دوكومينت` | `esbonio.server.server.EsbonioWorkspace.put_text_document` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك_جلب_نص_دوكومينت` | `esbonio.server.server.EsbonioWorkspace.get_text_document` | دالة |
| `يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك_حدّث_نص_دوكومينت` | `esbonio.server.server.EsbonioWorkspace.update_text_document` | دالة |
| `يسبونيو_سيرفير_فيتور_دوكومينت_لينك_كونتيكست` | `esbonio.server.feature.DocumentLinkContext` | دالة |
| `يسبونيو_سيرفير_فيتور_ديفينيتيون_تريجير` | `esbonio.server.feature.DefinitionTrigger` | دالة |
| `يسبونيو_سيرفير_فيتور_ديفينيتيون_كونتيكست` | `esbonio.server.feature.DefinitionContext` | دالة |
| `يسبونيو_سيرفير_فيتور_كومبليتيون_إعداد` | `esbonio.server.feature.CompletionConfig` | دالة |
| `يسبونيو_سيرفير_فيتور_كومبليتيون_تريجير` | `esbonio.server.feature.CompletionTrigger` | دالة |
| `يسبونيو_سيرفير_فيتور_كومبليتيون_كونتيكست` | `esbonio.server.feature.CompletionContext` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور` | `esbonio.server.feature.LanguageFeature` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_أغلق` | `esbonio.server.feature.LanguageFeature.document_close` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_افتح` | `esbonio.server.feature.LanguageFeature.document_open` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_تشانج` | `esbonio.server.feature.LanguageFeature.document_change` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_ساف` | `esbonio.server.feature.LanguageFeature.document_save` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_سيمبول` | `esbonio.server.feature.LanguageFeature.document_symbol` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_لينك` | `esbonio.server.feature.LanguageFeature.document_link` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_ديفينيتيون` | `esbonio.server.feature.LanguageFeature.definition` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_شوتدون` | `esbonio.server.feature.LanguageFeature.shutdown` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_كومبليتيون` | `esbonio.server.feature.LanguageFeature.completion` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_هوفير` | `esbonio.server.feature.LanguageFeature.hover` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_وركسباك_سيمبول` | `esbonio.server.feature.LanguageFeature.workspace_symbol` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_ينيتياليز` | `esbonio.server.feature.LanguageFeature.initialize` | دالة |
| `يسبونيو_سيرفير_فيتور_لانجواج_فيتور_ينيتياليزيد` | `esbonio.server.feature.LanguageFeature.initialized` | دالة |
| `يسبونيو_سيرفير_فيتور_هوفير_تريجير` | `esbonio.server.feature.HoverTrigger` | دالة |
| `يسبونيو_سيرفير_فيتور_هوفير_كونتيكست` | `esbonio.server.feature.HoverContext` | دالة |
| `يسبونيو_سيرفير_يفينتس_يفينت_ساورك` | `esbonio.server.events.EventSource` | دالة |
| `يسبونيو_سيرفير_يفينتس_يفينت_ساورك_أضف_ليستينير` | `esbonio.server.events.EventSource.add_listener` | دالة |
| `يسبونيو_سيرفير_يفينتس_يفينت_ساورك_تريجير` | `esbonio.server.events.EventSource.trigger` | دالة |
| `يسبونيو_كلي_بويلد_بارسير` | `esbonio.cli.build_parser` | دالة |
| `يسبونيو_كلي_حمّل_كوماند` | `esbonio.cli.load_command` | دالة |
| `يسبونيو_كلي_سفينكس_جلب_سفينكس_إعداد` | `esbonio.cli.sphinx.get_sphinx_config` | دالة |
| `يسبونيو_كلي_سفينكس_جلب_سفينكس_كلينت` | `esbonio.cli.sphinx.get_sphinx_client` | دالة |
| `يسبونيو_كلي_سفينكس_سفينكس_بويلد` | `esbonio.cli.sphinx.sphinx_build` | دالة |
| `يسبونيو_كلي_سفينكس_سيتوب_بويلد_ارجس` | `esbonio.cli.sphinx.setup_build_args` | دالة |
| `يسبونيو_كلي_سفينكس_سيتوب_تسجيل` | `esbonio.cli.sphinx.setup_logging` | دالة |
| `يسبونيو_كلي_سفينكس_سيتوب_كلي` | `esbonio.cli.sphinx.setup_cli` | دالة |
| `يسبونيو_كلي_سفينكس_هاندل_كلينت` | `esbonio.cli.sphinx.handle_client` | دالة |
| `يسبونيو_كلي_سيرفير_سيتوب_كلي` | `esbonio.cli.server.setup_cli` | دالة |
| `يسبونيو_كلي_سيرفير_سيتوب_كلي_ارجس` | `esbonio.cli.server.setup_cli_args` | دالة |
| `يسبونيو_كلي_سيرفير_شغّل_سيرفير` | `esbonio.cli.server.run_server` | دالة |
| `يسبونيو_كلي_مين` | `esbonio.cli.main` | دالة |
| `يسبونيو_سفينكس_اجينت_أنواع_IS_WIN` | `esbonio.sphinx_agent.types.IS_WIN` | ثابت |
| `يسبونيو_سفينكس_اجينت_أنواع_وري_IS_WIN` | `esbonio.sphinx_agent.types.uri.IS_WIN` | ثابت |
