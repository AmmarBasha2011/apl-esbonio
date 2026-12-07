"""مولّد تلقائياً — مكتبة esbonio لـ APL.

مكتبة esbonio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية esbonio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESBONIO_FUNCS = {
    "يسبونيو_سفينكس_اجينت_أنواع_إنشاء_ابليكاتيون_بارامس": "esbonio.sphinx_agent.types.CreateApplicationParams",
    "يسبونيو_سفينكس_اجينت_أنواع_إنشاء_ابليكاتيون_ريسبونس": "esbonio.sphinx_agent.types.CreateApplicationResponse",
    "يسبونيو_سفينكس_اجينت_أنواع_إنشاء_ابليكاتيون_ريكويست": "esbonio.sphinx_agent.types.CreateApplicationRequest",
    "يسبونيو_سفينكس_اجينت_أنواع_بروجريس_بارامس": "esbonio.sphinx_agent.types.ProgressParams",
    "يسبونيو_سفينكس_اجينت_أنواع_بروجريس_ميساج": "esbonio.sphinx_agent.types.ProgressMessage",
    "يسبونيو_سفينكس_اجينت_أنواع_بويلد_بارامس": "esbonio.sphinx_agent.types.BuildParams",
    "يسبونيو_سفينكس_اجينت_أنواع_بويلد_ريسبونس": "esbonio.sphinx_agent.types.BuildResponse",
    "يسبونيو_سفينكس_اجينت_أنواع_بويلد_ريكويست": "esbonio.sphinx_agent.types.BuildRequest",
    "يسبونيو_سفينكس_اجينت_أنواع_بويلد_نتيجة": "esbonio.sphinx_agent.types.BuildResult",
    "يسبونيو_سفينكس_اجينت_أنواع_ديريكتيفيس_ديريكتيف": "esbonio.sphinx_agent.types.directives.Directive",
    "يسبونيو_سفينكس_اجينت_أنواع_ديريكتيفيس_ديريكتيف_إلى_دب": "esbonio.sphinx_agent.types.directives.Directive.to_db",
    "يسبونيو_سفينكس_اجينت_أنواع_ديريكتيفيس_ديريكتيف_فروم_دب": "esbonio.sphinx_agent.types.directives.Directive.from_db",
    "يسبونيو_سفينكس_اجينت_أنواع_روليس_رول": "esbonio.sphinx_agent.types.roles.Role",
    "يسبونيو_سفينكس_اجينت_أنواع_روليس_رول_إلى_دب": "esbonio.sphinx_agent.types.roles.Role.to_db",
    "يسبونيو_سفينكس_اجينت_أنواع_روليس_رول_فروم_دب": "esbonio.sphinx_agent.types.roles.Role.from_db",
    "يسبونيو_سفينكس_اجينت_أنواع_سجل_ميساج": "esbonio.sphinx_agent.types.LogMessage",
    "يسبونيو_سفينكس_اجينت_أنواع_سجل_ميساج_بارامس": "esbonio.sphinx_agent.types.LogMessageParams",
    "يسبونيو_سفينكس_اجينت_أنواع_سفينكس_معلومات": "esbonio.sphinx_agent.types.SphinxInfo",
    "يسبونيو_سفينكس_اجينت_أنواع_لسب_بوسيتيون": "esbonio.sphinx_agent.types.lsp.Position",
    "يسبونيو_سفينكس_اجينت_أنواع_لسب_دياجنوستيك": "esbonio.sphinx_agent.types.lsp.Diagnostic",
    "يسبونيو_سفينكس_اجينت_أنواع_لسب_دياجنوستيك_سيفيريتي": "esbonio.sphinx_agent.types.lsp.DiagnosticSeverity",
    "يسبونيو_سفينكس_اجينت_أنواع_لسب_لوكاتيون": "esbonio.sphinx_agent.types.lsp.Location",
    "يسبونيو_سفينكس_اجينت_أنواع_لسب_مدى": "esbonio.sphinx_agent.types.lsp.Range",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_وري": "esbonio.sphinx_agent.types.uri.Uri",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_وري_إنشاء": "esbonio.sphinx_agent.types.uri.Uri.create",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_وري_اربط": "esbonio.sphinx_agent.types.uri.Uri.join",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_وري_اس_فس_مسار": "esbonio.sphinx_agent.types.uri.Uri.as_fs_path",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_وري_اس_نص": "esbonio.sphinx_agent.types.uri.Uri.as_string",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_وري_بارس": "esbonio.sphinx_agent.types.uri.Uri.parse",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_وري_ريسولف": "esbonio.sphinx_agent.types.uri.Uri.resolve",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_وري_فور_ملف": "esbonio.sphinx_agent.types.uri.Uri.for_file",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_وري_وهير": "esbonio.sphinx_agent.types.uri.Uri.where",
    "يسبونيو_سفينكس_اجينت_أنواع_يكسيت_نوتيفيكاتيون": "esbonio.sphinx_agent.types.ExitNotification",
    "يسبونيو_سفينكس_اجينت_أنواع_ينيتياليز_بارامس": "esbonio.sphinx_agent.types.InitializeParams",
    "يسبونيو_سفينكس_اجينت_أنواع_ينيتياليز_ريسبونس": "esbonio.sphinx_agent.types.InitializeResponse",
    "يسبونيو_سفينكس_اجينت_أنواع_ينيتياليز_ريكويست": "esbonio.sphinx_agent.types.InitializeRequest",
    "يسبونيو_سفينكس_اجينت_أنواع_ينيتياليز_نتيجة": "esbonio.sphinx_agent.types.InitializeResult",
    "يسبونيو_سفينكس_اجينت_داتاباس_داتاباس": "esbonio.sphinx_agent.database.Database",
    "يسبونيو_سفينكس_اجينت_داتاباس_داتاباس_أدرج_قيم": "esbonio.sphinx_agent.database.Database.insert_values",
    "يسبونيو_سفينكس_اجينت_داتاباس_داتاباس_امسح_تابل": "esbonio.sphinx_agent.database.Database.clear_table",
    "يسبونيو_سفينكس_اجينت_داتاباس_داتاباس_ينسور_تابل": "esbonio.sphinx_agent.database.Database.ensure_table",
    "يسبونيو_سيرفير_سيرفير_LS_بروتوكول": "esbonio.server.server.LSProtocol",
    "يسبونيو_سيرفير_سيرفير_دياجنوستيك_قائمة": "esbonio.server.server.DiagnosticList",
    "يسبونيو_سيرفير_سيرفير_دياجنوستيك_قائمة_ألحق": "esbonio.server.server.DiagnosticList.append",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير": "esbonio.server.server.EsbonioLanguageServer",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_أضف_دياجنوستيكس": "esbonio.server.server.EsbonioLanguageServer.add_diagnostics",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_أضف_فيتور": "esbonio.server.server.EsbonioLanguageServer.add_feature",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_امسح_دياجنوستيكس": "esbonio.server.server.EsbonioLanguageServer.clear_diagnostics",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_تزامن_دياجنوستيكس": "esbonio.server.server.EsbonioLanguageServer.sync_diagnostics",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_جلب_فيتور": "esbonio.server.server.EsbonioLanguageServer.get_feature",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_جلب_لانجواج_عند": "esbonio.server.server.EsbonioLanguageServer.get_language_at",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_حمّل_يكستينسيون": "esbonio.server.server.EsbonioLanguageServer.load_extension",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_شغّل_تاسك": "esbonio.server.server.EsbonioLanguageServer.run_task",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_ضبط_دياجنوستيكس": "esbonio.server.server.EsbonioLanguageServer.set_diagnostics",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_لسب_شوتدون": "esbonio.server.server.EsbonioLanguageServer.lsp_shutdown",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_ينيتياليز": "esbonio.server.server.EsbonioLanguageServer.initialize",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_لانجواج_سيرفير_ينيتياليزيد": "esbonio.server.server.EsbonioLanguageServer.initialized",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك": "esbonio.server.server.EsbonioWorkspace",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك_احذف_نص_دوكومينت": "esbonio.server.server.EsbonioWorkspace.remove_text_document",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك_بوت_نص_دوكومينت": "esbonio.server.server.EsbonioWorkspace.put_text_document",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك_جلب_نص_دوكومينت": "esbonio.server.server.EsbonioWorkspace.get_text_document",
    "يسبونيو_سيرفير_سيرفير_يسبونيو_وركسباك_حدّث_نص_دوكومينت": "esbonio.server.server.EsbonioWorkspace.update_text_document",
    "يسبونيو_سيرفير_فيتور_دوكومينت_لينك_كونتيكست": "esbonio.server.feature.DocumentLinkContext",
    "يسبونيو_سيرفير_فيتور_ديفينيتيون_تريجير": "esbonio.server.feature.DefinitionTrigger",
    "يسبونيو_سيرفير_فيتور_ديفينيتيون_كونتيكست": "esbonio.server.feature.DefinitionContext",
    "يسبونيو_سيرفير_فيتور_كومبليتيون_إعداد": "esbonio.server.feature.CompletionConfig",
    "يسبونيو_سيرفير_فيتور_كومبليتيون_تريجير": "esbonio.server.feature.CompletionTrigger",
    "يسبونيو_سيرفير_فيتور_كومبليتيون_كونتيكست": "esbonio.server.feature.CompletionContext",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور": "esbonio.server.feature.LanguageFeature",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_أغلق": "esbonio.server.feature.LanguageFeature.document_close",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_افتح": "esbonio.server.feature.LanguageFeature.document_open",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_تشانج": "esbonio.server.feature.LanguageFeature.document_change",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_ساف": "esbonio.server.feature.LanguageFeature.document_save",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_سيمبول": "esbonio.server.feature.LanguageFeature.document_symbol",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_دوكومينت_لينك": "esbonio.server.feature.LanguageFeature.document_link",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_ديفينيتيون": "esbonio.server.feature.LanguageFeature.definition",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_شوتدون": "esbonio.server.feature.LanguageFeature.shutdown",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_كومبليتيون": "esbonio.server.feature.LanguageFeature.completion",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_هوفير": "esbonio.server.feature.LanguageFeature.hover",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_وركسباك_سيمبول": "esbonio.server.feature.LanguageFeature.workspace_symbol",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_ينيتياليز": "esbonio.server.feature.LanguageFeature.initialize",
    "يسبونيو_سيرفير_فيتور_لانجواج_فيتور_ينيتياليزيد": "esbonio.server.feature.LanguageFeature.initialized",
    "يسبونيو_سيرفير_فيتور_هوفير_تريجير": "esbonio.server.feature.HoverTrigger",
    "يسبونيو_سيرفير_فيتور_هوفير_كونتيكست": "esbonio.server.feature.HoverContext",
    "يسبونيو_سيرفير_يفينتس_يفينت_ساورك": "esbonio.server.events.EventSource",
    "يسبونيو_سيرفير_يفينتس_يفينت_ساورك_أضف_ليستينير": "esbonio.server.events.EventSource.add_listener",
    "يسبونيو_سيرفير_يفينتس_يفينت_ساورك_تريجير": "esbonio.server.events.EventSource.trigger",
    "يسبونيو_كلي_بويلد_بارسير": "esbonio.cli.build_parser",
    "يسبونيو_كلي_حمّل_كوماند": "esbonio.cli.load_command",
    "يسبونيو_كلي_سفينكس_جلب_سفينكس_إعداد": "esbonio.cli.sphinx.get_sphinx_config",
    "يسبونيو_كلي_سفينكس_جلب_سفينكس_كلينت": "esbonio.cli.sphinx.get_sphinx_client",
    "يسبونيو_كلي_سفينكس_سفينكس_بويلد": "esbonio.cli.sphinx.sphinx_build",
    "يسبونيو_كلي_سفينكس_سيتوب_بويلد_ارجس": "esbonio.cli.sphinx.setup_build_args",
    "يسبونيو_كلي_سفينكس_سيتوب_تسجيل": "esbonio.cli.sphinx.setup_logging",
    "يسبونيو_كلي_سفينكس_سيتوب_كلي": "esbonio.cli.sphinx.setup_cli",
    "يسبونيو_كلي_سفينكس_هاندل_كلينت": "esbonio.cli.sphinx.handle_client",
    "يسبونيو_كلي_سيرفير_سيتوب_كلي": "esbonio.cli.server.setup_cli",
    "يسبونيو_كلي_سيرفير_سيتوب_كلي_ارجس": "esbonio.cli.server.setup_cli_args",
    "يسبونيو_كلي_سيرفير_شغّل_سيرفير": "esbonio.cli.server.run_server",
    "يسبونيو_كلي_مين": "esbonio.cli.main",
}

ESBONIO_CONSTS = {
    "يسبونيو_سفينكس_اجينت_أنواع_IS_WIN": "esbonio.sphinx_agent.types.IS_WIN",
    "يسبونيو_سفينكس_اجينت_أنواع_وري_IS_WIN": "esbonio.sphinx_agent.types.uri.IS_WIN",
}

IMPORT_MODULES = ['esbonio', 'esbonio.cli', 'esbonio.cli.server', 'esbonio.cli.sphinx', 'esbonio.server.events', 'esbonio.server.feature', 'esbonio.server.server', 'esbonio.sphinx_agent.database', 'esbonio.sphinx_agent.types', 'esbonio.sphinx_agent.types.directives', 'esbonio.sphinx_agent.types.lsp', 'esbonio.sphinx_agent.types.roles', 'esbonio.sphinx_agent.types.uri']
IMPORT_CHECK = r"(?<![\w.])(?:esbonio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESBONIO_HELP = [
    "# esbonio - مكتبة esbonio للغة APL",
]

_ESBONIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _esbonio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESBONIO_CONSTS:
        return ESBONIO_CONSTS[word]
    if word in ESBONIO_FUNCS:
        return ESBONIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESBONIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESBONIO_TOKEN.sub(_esbonio_replace, text)
