# مكتبة prefixmaps للغة APL

مكتبة prefixmaps للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `prefixmaps`.

## التثبيت

```
عمار مكتبة تحميل prefixmaps
```

أو من داخل مشروعك:

```apl
استورد prefixmaps
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `prefixmaps`، فلازم تكون متسطبة:

```
pip install prefixmaps
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 43، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريفيكسمابس_داتاموديل_كونتيكست_بريفيكس_يكسبانسيون` | `prefixmaps.datamodel.context.PrefixExpansion` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_بريفيكس_يكسبانسيون_فاليدات` | `prefixmaps.datamodel.context.PrefixExpansion.validate` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_بريفيكس_يكسبانسيون_كانونيكال` | `prefixmaps.datamodel.context.PrefixExpansion.canonical` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_ستاتوس_نوع` | `prefixmaps.datamodel.context.StatusType` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست` | `prefixmaps.datamodel.context.Context` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_أضف_بريفيكس` | `prefixmaps.datamodel.context.Context.add_prefix` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_اس_قاموس` | `prefixmaps.datamodel.context.Context.as_dict` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_اس_كونفيرتير` | `prefixmaps.datamodel.context.Context.as_converter` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_اس_يكستينديد_بريفيكس_طبّق` | `prefixmaps.datamodel.context.Context.as_extended_prefix_map` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_اس_ينفيرتيد_قاموس` | `prefixmaps.datamodel.context.Context.as_inverted_dict` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_بريفيكسيس` | `prefixmaps.datamodel.context.Context.prefixes` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_صفّي` | `prefixmaps.datamodel.context.Context.filter` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_فاليدات` | `prefixmaps.datamodel.context.Context.validate` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_كومبين` | `prefixmaps.datamodel.context.Context.combine` | دالة |
| `بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_ناميسباسيس` | `prefixmaps.datamodel.context.Context.namespaces` | دالة |
| `بريفيكسمابس_ينجيست_يتل_رونير_حمّل_كونتيكست_فروم_ساورك` | `prefixmaps.ingest.etl_runner.load_context_from_source` | دالة |
| `بريفيكسمابس_ينجيست_يتل_رونير_شغّل_يتل` | `prefixmaps.ingest.etl_runner.run_etl` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_بيوبورتال_فروم_بيوبورتال` | `prefixmaps.ingest.ingest_bioportal.from_bioportal` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_بيوبورتال_فروم_بيوبورتال_ملف` | `prefixmaps.ingest.ingest_bioportal.from_bioportal_file` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_بيوريجيستري_فروم_بيوريجيستري` | `prefixmaps.ingest.ingest_bioregistry.from_bioregistry` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_بيوريجيستري_فروم_بيوريجيستري_وبير` | `prefixmaps.ingest.ingest_bioregistry.from_bioregistry_upper` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_جسونلد_فروم_بريفيكسك` | `prefixmaps.ingest.ingest_jsonld.from_prefixcc` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_جسونلد_فروم_جسونلد_كونتيكست` | `prefixmaps.ingest.ingest_jsonld.from_jsonld_context` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_جسونلد_فروم_جسونلد_كونتيكست_ملف` | `prefixmaps.ingest.ingest_jsonld.from_jsonld_context_file` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_جسونلد_فروم_جسونلد_كونتيكست_ورل` | `prefixmaps.ingest.ingest_jsonld.from_jsonld_context_url` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_جو_بارس_جو_كسريفس` | `prefixmaps.ingest.ingest_go.parse_go_xrefs` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_جو_بارس_جو_كسريفس_فروم_ريموت` | `prefixmaps.ingest.ingest_go.parse_go_xrefs_from_remote` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_شاكل_فروم_شاكل_جراف` | `prefixmaps.ingest.ingest_shacl.from_shacl_graph` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_شاكل_فروم_شاكل_ملف` | `prefixmaps.ingest.ingest_shacl.from_shacl_file` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_شاكل_فروم_شاكل_ورل` | `prefixmaps.ingest.ingest_shacl.from_shacl_url` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_شاكل_فروم_وبو` | `prefixmaps.ingest.ingest_shacl.from_obo` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_لينكمل_فروم_سيمويب_كوراتيد` | `prefixmaps.ingest.ingest_linkml.from_semweb_curated` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_لينكمل_فروم_لينكمل` | `prefixmaps.ingest.ingest_linkml.from_linkml` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_لينكمل_فروم_لينكمل_ملف` | `prefixmaps.ingest.ingest_linkml.from_linkml_file` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_لينكمل_فروم_لينكمل_ورل` | `prefixmaps.ingest.ingest_linkml.from_linkml_url` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_و_3_يد_فروم_و_3_يد` | `prefixmaps.ingest.ingest_w3id.from_w3id` | دالة |
| `بريفيكسمابس_يو_بارسير_حمّل_كونتيكست` | `prefixmaps.io.parser.load_context` | دالة |
| `بريفيكسمابس_يو_بارسير_حمّل_كونتيكستس_ميتا` | `prefixmaps.io.parser.load_contexts_meta` | دالة |
| `بريفيكسمابس_يو_بارسير_حمّل_كونفيرتير` | `prefixmaps.io.parser.load_converter` | دالة |
| `بريفيكسمابس_يو_بارسير_حمّل_مولتي_كونتيكست` | `prefixmaps.io.parser.load_multi_context` | دالة |
| `بريفيكسمابس_يو_بارسير_كونتيكست_فروم_ملف` | `prefixmaps.io.parser.context_from_file` | دالة |
| `بريفيكسمابس_يو_بارسير_كونتيكست_مسار` | `prefixmaps.io.parser.context_path` | دالة |
| `بريفيكسمابس_يو_وريتير_كونتيكست_إلى_ملف` | `prefixmaps.io.writer.context_to_file` | دالة |
| `بريفيكسمابس_ينجيست_ينجيست_بيوبورتال_كوراتيد_PATH` | `prefixmaps.ingest.ingest_bioportal.CURATED_PATH` | ثابت |
| `بريفيكسمابس_ينجيست_ينجيست_جسونلد_AT_كونتيكست` | `prefixmaps.ingest.ingest_jsonld.AT_CONTEXT` | ثابت |
| `بريفيكسمابس_ينجيست_ينجيست_جو_URL` | `prefixmaps.ingest.ingest_go.URL` | ثابت |
| `بريفيكسمابس_ينجيست_ينجيست_و_3_يد_API_LIST_CALL` | `prefixmaps.ingest.ingest_w3id.API_LIST_CALL` | ثابت |
