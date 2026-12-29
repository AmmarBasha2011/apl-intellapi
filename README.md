Last updated: 2026-12-08

# مكتبة intellapi للغة APL

مكتبة intellapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `intellapi`.

## التثبيت

```
عمار مكتبة تحميل intellapi
```

أو من داخل مشروعك:

```apl
استورد intellapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `intellapi`، فلازم تكون متسطبة:

```
pip install intellapi
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 80، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينتيلابي_إعداد_احذف_ابي_مفتاح` | `intellapi.config.delete_api_key` | دالة |
| `ينتيلابي_إعداد_اقرأ_بروجيكت_إعداد` | `intellapi.config.read_project_config` | دالة |
| `ينتيلابي_إعداد_اقرأ_وسير_إعداد` | `intellapi.config.read_user_config` | دالة |
| `ينتيلابي_إعداد_اكتب_بروجيكت_إعداد` | `intellapi.config.write_project_config` | دالة |
| `ينتيلابي_إعداد_اكتب_وسير_إعداد` | `intellapi.config.write_user_config` | دالة |
| `ينتيلابي_إعداد_اوتبوت_فورمات` | `intellapi.config.OutputFormat` | دالة |
| `ينتيلابي_إعداد_بروفيدير` | `intellapi.config.Provider` | دالة |
| `ينتيلابي_إعداد_جد_بروجيكت_إعداد` | `intellapi.config.find_project_config` | دالة |
| `ينتيلابي_إعداد_حدّث_وسير_إعداد` | `intellapi.config.update_user_config` | دالة |
| `ينتيلابي_إعداد_ريتريف_ابي_مفتاح` | `intellapi.config.retrieve_api_key` | دالة |
| `ينتيلابي_إعداد_ريسولف_إعداد` | `intellapi.config.resolve_config` | دالة |
| `ينتيلابي_إعداد_ستور_ابي_مفتاح` | `intellapi.config.store_api_key` | دالة |
| `ينتيلابي_إعداد_ينتيلابي_إعداد` | `intellapi.config.IntellapiConfig` | دالة |
| `ينتيلابي_إعداد_ينتيلابي_إعداد_ديسبلي_قاموس` | `intellapi.config.IntellapiConfig.display_dict` | دالة |
| `ينتيلابي_بروفيديرس_أساس_أساس_بروفيدير` | `intellapi.providers.base.BaseProvider` | دالة |
| `ينتيلابي_بروفيديرس_أساس_أساس_بروفيدير_فاليدات_كونيكتيون` | `intellapi.providers.base.BaseProvider.validate_connection` | دالة |
| `ينتيلابي_بروفيديرس_أساس_أساس_بروفيدير_كومبليت` | `intellapi.providers.base.BaseProvider.complete` | دالة |
| `ينتيلابي_بروفيديرس_أساس_بروفيدير_ريسبونس` | `intellapi.providers.base.ProviderResponse` | دالة |
| `ينتيلابي_بروفيديرس_انثروبيك_ناتيف_انثروبيك_ناتيف_بروفيدير` | `intellapi.providers.anthropic_native.AnthropicNativeProvider` | دالة |
| `ينتيلابي_بروفيديرس_انثروبيك_ناتيف_انثروبيك_ناتيف_بروفيدير_فاليدات_كونيكتيون` | `intellapi.providers.anthropic_native.AnthropicNativeProvider.validate_connection` | دالة |
| `ينتيلابي_بروفيديرس_انثروبيك_ناتيف_انثروبيك_ناتيف_بروفيدير_كومبليت` | `intellapi.providers.anthropic_native.AnthropicNativeProvider.complete` | دالة |
| `ينتيلابي_بروفيديرس_بيدروك_ناتيف_بيدروك_ناتيف_بروفيدير` | `intellapi.providers.bedrock_native.BedrockNativeProvider` | دالة |
| `ينتيلابي_بروفيديرس_بيدروك_ناتيف_بيدروك_ناتيف_بروفيدير_فاليدات_كونيكتيون` | `intellapi.providers.bedrock_native.BedrockNativeProvider.validate_connection` | دالة |
| `ينتيلابي_بروفيديرس_بيدروك_ناتيف_بيدروك_ناتيف_بروفيدير_كومبليت` | `intellapi.providers.bedrock_native.BedrockNativeProvider.complete` | دالة |
| `ينتيلابي_بروفيديرس_وبيني_كومباتيبل_افتح_AI_كومباتيبل_بروفيدير` | `intellapi.providers.openai_compatible.OpenAICompatibleProvider` | دالة |
| `ينتيلابي_بروفيديرس_وبيني_كومباتيبل_افتح_AI_كومباتيبل_بروفيدير_فاليدات_كونيكتيون` | `intellapi.providers.openai_compatible.OpenAICompatibleProvider.validate_connection` | دالة |
| `ينتيلابي_بروفيديرس_وبيني_كومباتيبل_افتح_AI_كومباتيبل_بروفيدير_كومبليت` | `intellapi.providers.openai_compatible.OpenAICompatibleProvider.complete` | دالة |
| `ينتيلابي_بريفاسي_بريفاسي_صفّي_نتيجة` | `intellapi.privacy.PrivacyFilterResult` | دالة |
| `ينتيلابي_بريفاسي_برينت_اوديت_سجل` | `intellapi.privacy.print_audit_log` | دالة |
| `ينتيلابي_بريفاسي_صفّي_فيليس` | `intellapi.privacy.filter_files` | دالة |
| `ينتيلابي_جينيراتور_بيبيلين_شغّل_بيبيلين` | `intellapi.generator.pipeline.run_pipeline` | دالة |
| `ينتيلابي_جينيراتور_رينديرير_ريندير_بلينتيكست` | `intellapi.generator.renderer.render_plaintext` | دالة |
| `ينتيلابي_جينيراتور_رينديرير_ريندير_ماركدون` | `intellapi.generator.renderer.render_markdown` | دالة |
| `ينتيلابي_سكانير_أساس_يكستراكتور_أساس_يكستراكتور` | `intellapi.scanner.base_extractor.BaseExtractor` | دالة |
| `ينتيلابي_سكانير_أساس_يكستراكتور_أساس_يكستراكتور_يكستراكت` | `intellapi.scanner.base_extractor.BaseExtractor.extract` | دالة |
| `ينتيلابي_سكانير_بيثون_يكستراكتور_بيثون_يكستراكتور` | `intellapi.scanner.python_extractor.PythonExtractor` | دالة |
| `ينتيلابي_سكانير_بيثون_يكستراكتور_بيثون_يكستراكتور_يكستراكت` | `intellapi.scanner.python_extractor.PythonExtractor.extract` | دالة |
| `ينتيلابي_سكانير_فراميورك_ديتيكتور_باكيند_كانديدات` | `intellapi.scanner.framework_detector.BackendCandidate` | دالة |
| `ينتيلابي_سكانير_فراميورك_ديتيكتور_ديتيكت_فراميورك` | `intellapi.scanner.framework_detector.detect_framework` | دالة |
| `ينتيلابي_سكانير_فراميورك_ديتيكتور_ديتيكتيون_نتيجة` | `intellapi.scanner.framework_detector.DetectionResult` | دالة |
| `ينتيلابي_سكانير_فراميورك_ديتيكتور_ديسكوفير_باكيند_كانديداتيس` | `intellapi.scanner.framework_detector.discover_backend_candidates` | دالة |
| `ينتيلابي_سكانير_ملف_ديسكوفيري_ديسكوفير_فيليس` | `intellapi.scanner.file_discovery.discover_files` | دالة |
| `ينتيلابي_سكانير_نود_يكستراكتور_نود_يكستراكتور` | `intellapi.scanner.node_extractor.NodeExtractor` | دالة |
| `ينتيلابي_سكانير_نود_يكستراكتور_نود_يكستراكتور_يكستراكت` | `intellapi.scanner.node_extractor.NodeExtractor.extract` | دالة |
| `ينتيلابي_سكانير_ير_بارام_معلومات` | `intellapi.scanner.ir.ParamInfo` | دالة |
| `ينتيلابي_سكانير_ير_فيلد_معلومات` | `intellapi.scanner.ir.FieldInfo` | دالة |
| `ينتيلابي_سكانير_ير_موديل_معلومات` | `intellapi.scanner.ir.ModelInfo` | دالة |
| `ينتيلابي_سكانير_ير_ينتيرميديات_ريبريسينتاتيون` | `intellapi.scanner.ir.IntermediateRepresentation` | دالة |
| `ينتيلابي_سكانير_ير_يندبوينت_معلومات` | `intellapi.scanner.ir.EndpointInfo` | دالة |
| `ينتيلابي_كلي_إعداد_شو` | `intellapi.cli.config_show` | دالة |
| `ينتيلابي_كلي_إعداد_ضبط` | `intellapi.cli.config_set` | دالة |
| `ينتيلابي_كلي_جينيرات` | `intellapi.cli.generate` | دالة |
| `ينتيلابي_كلي_دوكتور` | `intellapi.cli.doctor` | دالة |
| `ينتيلابي_كلي_مين` | `intellapi.cli.main` | دالة |
| `ينتيلابي_كلي_ينيت` | `intellapi.cli.init` | دالة |
| `ينتيلابي_لم_برومبتس_بويلد_ريبير_برومبت` | `intellapi.llm.prompts.build_repair_prompt` | دالة |
| `ينتيلابي_لم_برومبتس_بويلد_سيستيم_برومبت` | `intellapi.llm.prompts.build_system_prompt` | دالة |
| `ينتيلابي_لم_برومبتس_بويلد_وسير_برومبت` | `intellapi.llm.prompts.build_user_prompt` | دالة |
| `ينتيلابي_لم_ستشيماس_باراميتير_دوك` | `intellapi.llm.schemas.ParameterDoc` | دالة |
| `ينتيلابي_لم_ستشيماس_دوكومينتاتيون_درافت` | `intellapi.llm.schemas.DocumentationDraft` | دالة |
| `ينتيلابي_لم_ستشيماس_ريسبونس_دوك` | `intellapi.llm.schemas.ResponseDoc` | دالة |
| `ينتيلابي_لم_ستشيماس_ريسبونس_دوك_سترينجيفي_يكسامبل` | `intellapi.llm.schemas.ResponseDoc.stringify_example` | دالة |
| `ينتيلابي_لم_ستشيماس_ريكويست_بودي_دوك` | `intellapi.llm.schemas.RequestBodyDoc` | دالة |
| `ينتيلابي_لم_ستشيماس_ريكويست_بودي_دوك_سترينجيفي_يكسامبل` | `intellapi.llm.schemas.RequestBodyDoc.stringify_example` | دالة |
| `ينتيلابي_لم_ستشيماس_فيلد_دوك` | `intellapi.llm.schemas.FieldDoc` | دالة |
| `ينتيلابي_لم_ستشيماس_موديل_دوك` | `intellapi.llm.schemas.ModelDoc` | دالة |
| `ينتيلابي_لم_ستشيماس_يكسامبل_دوك` | `intellapi.llm.schemas.ExampleDoc` | دالة |
| `ينتيلابي_لم_ستشيماس_يندبوينت_دوك` | `intellapi.llm.schemas.EndpointDoc` | دالة |
| `ينتيلابي_لم_كلينت_LLM_كلينت` | `intellapi.llm.client.LLMClient` | دالة |
| `ينتيلابي_لم_كلينت_LLM_كلينت_جينيرات_دوكومينتاتيون` | `intellapi.llm.client.LLMClient.generate_documentation` | دالة |
| `ينتيلابي_لم_كلينت_LLM_كلينت_فاليدات_كونيكتيون` | `intellapi.llm.client.LLMClient.validate_connection` | دالة |
| `ينتيلابي_وبينابي_حمّل_وبينابي_سبيك` | `intellapi.openapi.load_openapi_spec` | دالة |
| `ينتيلابي_وبينابي_ميرج_وبينابي_ينتو_ير` | `intellapi.openapi.merge_openapi_into_ir` | دالة |
| `ينتيلابي_وتيلس_إنشاء_بروجريس` | `intellapi.utils.create_progress` | دالة |
| `ينتيلابي_وتيلس_برينت_خطأ` | `intellapi.utils.print_error` | دالة |
| `ينتيلابي_وتيلس_برينت_سوكسيس` | `intellapi.utils.print_success` | دالة |
| `ينتيلابي_وتيلس_برينت_معلومات` | `intellapi.utils.print_info` | دالة |
| `ينتيلابي_وتيلس_برينت_موتيد` | `intellapi.utils.print_muted` | دالة |
| `ينتيلابي_وتيلس_برينت_وارنينج` | `intellapi.utils.print_warning` | دالة |
| `ينتيلابي_وتيلس_ماسك_سيكريت` | `intellapi.utils.mask_secret` | دالة |
| `ينتيلابي_إعداد_اوتبوت_فورمات_BOTH` | `intellapi.config.OutputFormat.BOTH` | ثابت |
| `ينتيلابي_إعداد_اوتبوت_فورمات_MD` | `intellapi.config.OutputFormat.MD` | ثابت |
| `ينتيلابي_إعداد_اوتبوت_فورمات_TXT` | `intellapi.config.OutputFormat.TXT` | ثابت |
| `ينتيلابي_إعداد_بروجيكت_إعداد_FILE` | `intellapi.config.PROJECT_CONFIG_FILE` | ثابت |
| `ينتيلابي_إعداد_بروفيدير_انثروبيك` | `intellapi.config.Provider.ANTHROPIC` | ثابت |
| `ينتيلابي_إعداد_بروفيدير_بيدروك` | `intellapi.config.Provider.BEDROCK` | ثابت |
| `ينتيلابي_إعداد_بروفيدير_وبيني_كومباتيبل` | `intellapi.config.Provider.OPENAI_COMPATIBLE` | ثابت |
| `ينتيلابي_إعداد_كيرينج_سيرفيك` | `intellapi.config.KEYRING_SERVICE` | ثابت |
| `ينتيلابي_بريفاسي_افتراضي_MAX_FILE_SIZE` | `intellapi.privacy.DEFAULT_MAX_FILE_SIZE` | ثابت |
