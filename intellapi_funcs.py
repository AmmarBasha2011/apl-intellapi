"""مولّد تلقائياً — مكتبة intellapi لـ APL.

مكتبة intellapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية intellapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INTELLAPI_FUNCS = {
    "ينتيلابي_إعداد_احذف_ابي_مفتاح": "intellapi.config.delete_api_key",
    "ينتيلابي_إعداد_اقرأ_بروجيكت_إعداد": "intellapi.config.read_project_config",
    "ينتيلابي_إعداد_اقرأ_وسير_إعداد": "intellapi.config.read_user_config",
    "ينتيلابي_إعداد_اكتب_بروجيكت_إعداد": "intellapi.config.write_project_config",
    "ينتيلابي_إعداد_اكتب_وسير_إعداد": "intellapi.config.write_user_config",
    "ينتيلابي_إعداد_اوتبوت_فورمات": "intellapi.config.OutputFormat",
    "ينتيلابي_إعداد_بروفيدير": "intellapi.config.Provider",
    "ينتيلابي_إعداد_جد_بروجيكت_إعداد": "intellapi.config.find_project_config",
    "ينتيلابي_إعداد_حدّث_وسير_إعداد": "intellapi.config.update_user_config",
    "ينتيلابي_إعداد_ريتريف_ابي_مفتاح": "intellapi.config.retrieve_api_key",
    "ينتيلابي_إعداد_ريسولف_إعداد": "intellapi.config.resolve_config",
    "ينتيلابي_إعداد_ستور_ابي_مفتاح": "intellapi.config.store_api_key",
    "ينتيلابي_إعداد_ينتيلابي_إعداد": "intellapi.config.IntellapiConfig",
    "ينتيلابي_إعداد_ينتيلابي_إعداد_ديسبلي_قاموس": "intellapi.config.IntellapiConfig.display_dict",
    "ينتيلابي_بروفيديرس_أساس_أساس_بروفيدير": "intellapi.providers.base.BaseProvider",
    "ينتيلابي_بروفيديرس_أساس_أساس_بروفيدير_فاليدات_كونيكتيون": "intellapi.providers.base.BaseProvider.validate_connection",
    "ينتيلابي_بروفيديرس_أساس_أساس_بروفيدير_كومبليت": "intellapi.providers.base.BaseProvider.complete",
    "ينتيلابي_بروفيديرس_أساس_بروفيدير_ريسبونس": "intellapi.providers.base.ProviderResponse",
    "ينتيلابي_بروفيديرس_انثروبيك_ناتيف_انثروبيك_ناتيف_بروفيدير": "intellapi.providers.anthropic_native.AnthropicNativeProvider",
    "ينتيلابي_بروفيديرس_انثروبيك_ناتيف_انثروبيك_ناتيف_بروفيدير_فاليدات_كونيكتيون": "intellapi.providers.anthropic_native.AnthropicNativeProvider.validate_connection",
    "ينتيلابي_بروفيديرس_انثروبيك_ناتيف_انثروبيك_ناتيف_بروفيدير_كومبليت": "intellapi.providers.anthropic_native.AnthropicNativeProvider.complete",
    "ينتيلابي_بروفيديرس_بيدروك_ناتيف_بيدروك_ناتيف_بروفيدير": "intellapi.providers.bedrock_native.BedrockNativeProvider",
    "ينتيلابي_بروفيديرس_بيدروك_ناتيف_بيدروك_ناتيف_بروفيدير_فاليدات_كونيكتيون": "intellapi.providers.bedrock_native.BedrockNativeProvider.validate_connection",
    "ينتيلابي_بروفيديرس_بيدروك_ناتيف_بيدروك_ناتيف_بروفيدير_كومبليت": "intellapi.providers.bedrock_native.BedrockNativeProvider.complete",
    "ينتيلابي_بروفيديرس_وبيني_كومباتيبل_افتح_AI_كومباتيبل_بروفيدير": "intellapi.providers.openai_compatible.OpenAICompatibleProvider",
    "ينتيلابي_بروفيديرس_وبيني_كومباتيبل_افتح_AI_كومباتيبل_بروفيدير_فاليدات_كونيكتيون": "intellapi.providers.openai_compatible.OpenAICompatibleProvider.validate_connection",
    "ينتيلابي_بروفيديرس_وبيني_كومباتيبل_افتح_AI_كومباتيبل_بروفيدير_كومبليت": "intellapi.providers.openai_compatible.OpenAICompatibleProvider.complete",
    "ينتيلابي_بريفاسي_بريفاسي_صفّي_نتيجة": "intellapi.privacy.PrivacyFilterResult",
    "ينتيلابي_بريفاسي_برينت_اوديت_سجل": "intellapi.privacy.print_audit_log",
    "ينتيلابي_بريفاسي_صفّي_فيليس": "intellapi.privacy.filter_files",
    "ينتيلابي_جينيراتور_بيبيلين_شغّل_بيبيلين": "intellapi.generator.pipeline.run_pipeline",
    "ينتيلابي_جينيراتور_رينديرير_ريندير_بلينتيكست": "intellapi.generator.renderer.render_plaintext",
    "ينتيلابي_جينيراتور_رينديرير_ريندير_ماركدون": "intellapi.generator.renderer.render_markdown",
    "ينتيلابي_سكانير_أساس_يكستراكتور_أساس_يكستراكتور": "intellapi.scanner.base_extractor.BaseExtractor",
    "ينتيلابي_سكانير_أساس_يكستراكتور_أساس_يكستراكتور_يكستراكت": "intellapi.scanner.base_extractor.BaseExtractor.extract",
    "ينتيلابي_سكانير_بيثون_يكستراكتور_بيثون_يكستراكتور": "intellapi.scanner.python_extractor.PythonExtractor",
    "ينتيلابي_سكانير_بيثون_يكستراكتور_بيثون_يكستراكتور_يكستراكت": "intellapi.scanner.python_extractor.PythonExtractor.extract",
    "ينتيلابي_سكانير_فراميورك_ديتيكتور_باكيند_كانديدات": "intellapi.scanner.framework_detector.BackendCandidate",
    "ينتيلابي_سكانير_فراميورك_ديتيكتور_ديتيكت_فراميورك": "intellapi.scanner.framework_detector.detect_framework",
    "ينتيلابي_سكانير_فراميورك_ديتيكتور_ديتيكتيون_نتيجة": "intellapi.scanner.framework_detector.DetectionResult",
    "ينتيلابي_سكانير_فراميورك_ديتيكتور_ديسكوفير_باكيند_كانديداتيس": "intellapi.scanner.framework_detector.discover_backend_candidates",
    "ينتيلابي_سكانير_ملف_ديسكوفيري_ديسكوفير_فيليس": "intellapi.scanner.file_discovery.discover_files",
    "ينتيلابي_سكانير_نود_يكستراكتور_نود_يكستراكتور": "intellapi.scanner.node_extractor.NodeExtractor",
    "ينتيلابي_سكانير_نود_يكستراكتور_نود_يكستراكتور_يكستراكت": "intellapi.scanner.node_extractor.NodeExtractor.extract",
    "ينتيلابي_سكانير_ير_بارام_معلومات": "intellapi.scanner.ir.ParamInfo",
    "ينتيلابي_سكانير_ير_فيلد_معلومات": "intellapi.scanner.ir.FieldInfo",
    "ينتيلابي_سكانير_ير_موديل_معلومات": "intellapi.scanner.ir.ModelInfo",
    "ينتيلابي_سكانير_ير_ينتيرميديات_ريبريسينتاتيون": "intellapi.scanner.ir.IntermediateRepresentation",
    "ينتيلابي_سكانير_ير_يندبوينت_معلومات": "intellapi.scanner.ir.EndpointInfo",
    "ينتيلابي_كلي_إعداد_شو": "intellapi.cli.config_show",
    "ينتيلابي_كلي_إعداد_ضبط": "intellapi.cli.config_set",
    "ينتيلابي_كلي_جينيرات": "intellapi.cli.generate",
    "ينتيلابي_كلي_دوكتور": "intellapi.cli.doctor",
    "ينتيلابي_كلي_مين": "intellapi.cli.main",
    "ينتيلابي_كلي_ينيت": "intellapi.cli.init",
    "ينتيلابي_لم_برومبتس_بويلد_ريبير_برومبت": "intellapi.llm.prompts.build_repair_prompt",
    "ينتيلابي_لم_برومبتس_بويلد_سيستيم_برومبت": "intellapi.llm.prompts.build_system_prompt",
    "ينتيلابي_لم_برومبتس_بويلد_وسير_برومبت": "intellapi.llm.prompts.build_user_prompt",
    "ينتيلابي_لم_ستشيماس_باراميتير_دوك": "intellapi.llm.schemas.ParameterDoc",
    "ينتيلابي_لم_ستشيماس_دوكومينتاتيون_درافت": "intellapi.llm.schemas.DocumentationDraft",
    "ينتيلابي_لم_ستشيماس_ريسبونس_دوك": "intellapi.llm.schemas.ResponseDoc",
    "ينتيلابي_لم_ستشيماس_ريسبونس_دوك_سترينجيفي_يكسامبل": "intellapi.llm.schemas.ResponseDoc.stringify_example",
    "ينتيلابي_لم_ستشيماس_ريكويست_بودي_دوك": "intellapi.llm.schemas.RequestBodyDoc",
    "ينتيلابي_لم_ستشيماس_ريكويست_بودي_دوك_سترينجيفي_يكسامبل": "intellapi.llm.schemas.RequestBodyDoc.stringify_example",
    "ينتيلابي_لم_ستشيماس_فيلد_دوك": "intellapi.llm.schemas.FieldDoc",
    "ينتيلابي_لم_ستشيماس_موديل_دوك": "intellapi.llm.schemas.ModelDoc",
    "ينتيلابي_لم_ستشيماس_يكسامبل_دوك": "intellapi.llm.schemas.ExampleDoc",
    "ينتيلابي_لم_ستشيماس_يندبوينت_دوك": "intellapi.llm.schemas.EndpointDoc",
    "ينتيلابي_لم_كلينت_LLM_كلينت": "intellapi.llm.client.LLMClient",
    "ينتيلابي_لم_كلينت_LLM_كلينت_جينيرات_دوكومينتاتيون": "intellapi.llm.client.LLMClient.generate_documentation",
    "ينتيلابي_لم_كلينت_LLM_كلينت_فاليدات_كونيكتيون": "intellapi.llm.client.LLMClient.validate_connection",
    "ينتيلابي_وبينابي_حمّل_وبينابي_سبيك": "intellapi.openapi.load_openapi_spec",
    "ينتيلابي_وبينابي_ميرج_وبينابي_ينتو_ير": "intellapi.openapi.merge_openapi_into_ir",
    "ينتيلابي_وتيلس_إنشاء_بروجريس": "intellapi.utils.create_progress",
    "ينتيلابي_وتيلس_برينت_خطأ": "intellapi.utils.print_error",
    "ينتيلابي_وتيلس_برينت_سوكسيس": "intellapi.utils.print_success",
    "ينتيلابي_وتيلس_برينت_معلومات": "intellapi.utils.print_info",
    "ينتيلابي_وتيلس_برينت_موتيد": "intellapi.utils.print_muted",
    "ينتيلابي_وتيلس_برينت_وارنينج": "intellapi.utils.print_warning",
    "ينتيلابي_وتيلس_ماسك_سيكريت": "intellapi.utils.mask_secret",
}

INTELLAPI_CONSTS = {
    "ينتيلابي_إعداد_اوتبوت_فورمات_BOTH": "intellapi.config.OutputFormat.BOTH",
    "ينتيلابي_إعداد_اوتبوت_فورمات_MD": "intellapi.config.OutputFormat.MD",
    "ينتيلابي_إعداد_اوتبوت_فورمات_TXT": "intellapi.config.OutputFormat.TXT",
    "ينتيلابي_إعداد_بروجيكت_إعداد_FILE": "intellapi.config.PROJECT_CONFIG_FILE",
    "ينتيلابي_إعداد_بروفيدير_انثروبيك": "intellapi.config.Provider.ANTHROPIC",
    "ينتيلابي_إعداد_بروفيدير_بيدروك": "intellapi.config.Provider.BEDROCK",
    "ينتيلابي_إعداد_بروفيدير_وبيني_كومباتيبل": "intellapi.config.Provider.OPENAI_COMPATIBLE",
    "ينتيلابي_إعداد_كيرينج_سيرفيك": "intellapi.config.KEYRING_SERVICE",
    "ينتيلابي_بريفاسي_افتراضي_MAX_FILE_SIZE": "intellapi.privacy.DEFAULT_MAX_FILE_SIZE",
}

IMPORT_MODULES = ['intellapi', 'intellapi.cli', 'intellapi.config', 'intellapi.generator.pipeline', 'intellapi.generator.renderer', 'intellapi.llm.client', 'intellapi.llm.prompts', 'intellapi.llm.schemas', 'intellapi.openapi', 'intellapi.privacy', 'intellapi.providers.anthropic_native', 'intellapi.providers.base', 'intellapi.providers.bedrock_native', 'intellapi.providers.openai_compatible', 'intellapi.scanner.base_extractor', 'intellapi.scanner.file_discovery', 'intellapi.scanner.framework_detector', 'intellapi.scanner.ir', 'intellapi.scanner.node_extractor', 'intellapi.scanner.python_extractor', 'intellapi.utils']
IMPORT_CHECK = r"(?<![\w.])(?:intellapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INTELLAPI_HELP = [
    "# intellapi - مكتبة intellapi للغة APL",
]

_INTELLAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _intellapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INTELLAPI_CONSTS:
        return INTELLAPI_CONSTS[word]
    if word in INTELLAPI_FUNCS:
        return INTELLAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INTELLAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INTELLAPI_TOKEN.sub(_intellapi_replace, text)
