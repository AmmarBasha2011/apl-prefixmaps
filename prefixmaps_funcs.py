"""مولّد تلقائياً — مكتبة prefixmaps لـ APL.

مكتبة prefixmaps للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prefixmaps، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREFIXMAPS_FUNCS = {
    "بريفيكسمابس_داتاموديل_كونتيكست_بريفيكس_يكسبانسيون": "prefixmaps.datamodel.context.PrefixExpansion",
    "بريفيكسمابس_داتاموديل_كونتيكست_بريفيكس_يكسبانسيون_فاليدات": "prefixmaps.datamodel.context.PrefixExpansion.validate",
    "بريفيكسمابس_داتاموديل_كونتيكست_بريفيكس_يكسبانسيون_كانونيكال": "prefixmaps.datamodel.context.PrefixExpansion.canonical",
    "بريفيكسمابس_داتاموديل_كونتيكست_ستاتوس_نوع": "prefixmaps.datamodel.context.StatusType",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست": "prefixmaps.datamodel.context.Context",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_أضف_بريفيكس": "prefixmaps.datamodel.context.Context.add_prefix",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_اس_قاموس": "prefixmaps.datamodel.context.Context.as_dict",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_اس_كونفيرتير": "prefixmaps.datamodel.context.Context.as_converter",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_اس_يكستينديد_بريفيكس_طبّق": "prefixmaps.datamodel.context.Context.as_extended_prefix_map",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_اس_ينفيرتيد_قاموس": "prefixmaps.datamodel.context.Context.as_inverted_dict",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_بريفيكسيس": "prefixmaps.datamodel.context.Context.prefixes",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_صفّي": "prefixmaps.datamodel.context.Context.filter",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_فاليدات": "prefixmaps.datamodel.context.Context.validate",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_كومبين": "prefixmaps.datamodel.context.Context.combine",
    "بريفيكسمابس_داتاموديل_كونتيكست_كونتيكست_ناميسباسيس": "prefixmaps.datamodel.context.Context.namespaces",
    "بريفيكسمابس_ينجيست_يتل_رونير_حمّل_كونتيكست_فروم_ساورك": "prefixmaps.ingest.etl_runner.load_context_from_source",
    "بريفيكسمابس_ينجيست_يتل_رونير_شغّل_يتل": "prefixmaps.ingest.etl_runner.run_etl",
    "بريفيكسمابس_ينجيست_ينجيست_بيوبورتال_فروم_بيوبورتال": "prefixmaps.ingest.ingest_bioportal.from_bioportal",
    "بريفيكسمابس_ينجيست_ينجيست_بيوبورتال_فروم_بيوبورتال_ملف": "prefixmaps.ingest.ingest_bioportal.from_bioportal_file",
    "بريفيكسمابس_ينجيست_ينجيست_بيوريجيستري_فروم_بيوريجيستري": "prefixmaps.ingest.ingest_bioregistry.from_bioregistry",
    "بريفيكسمابس_ينجيست_ينجيست_بيوريجيستري_فروم_بيوريجيستري_وبير": "prefixmaps.ingest.ingest_bioregistry.from_bioregistry_upper",
    "بريفيكسمابس_ينجيست_ينجيست_جسونلد_فروم_بريفيكسك": "prefixmaps.ingest.ingest_jsonld.from_prefixcc",
    "بريفيكسمابس_ينجيست_ينجيست_جسونلد_فروم_جسونلد_كونتيكست": "prefixmaps.ingest.ingest_jsonld.from_jsonld_context",
    "بريفيكسمابس_ينجيست_ينجيست_جسونلد_فروم_جسونلد_كونتيكست_ملف": "prefixmaps.ingest.ingest_jsonld.from_jsonld_context_file",
    "بريفيكسمابس_ينجيست_ينجيست_جسونلد_فروم_جسونلد_كونتيكست_ورل": "prefixmaps.ingest.ingest_jsonld.from_jsonld_context_url",
    "بريفيكسمابس_ينجيست_ينجيست_جو_بارس_جو_كسريفس": "prefixmaps.ingest.ingest_go.parse_go_xrefs",
    "بريفيكسمابس_ينجيست_ينجيست_جو_بارس_جو_كسريفس_فروم_ريموت": "prefixmaps.ingest.ingest_go.parse_go_xrefs_from_remote",
    "بريفيكسمابس_ينجيست_ينجيست_شاكل_فروم_شاكل_جراف": "prefixmaps.ingest.ingest_shacl.from_shacl_graph",
    "بريفيكسمابس_ينجيست_ينجيست_شاكل_فروم_شاكل_ملف": "prefixmaps.ingest.ingest_shacl.from_shacl_file",
    "بريفيكسمابس_ينجيست_ينجيست_شاكل_فروم_شاكل_ورل": "prefixmaps.ingest.ingest_shacl.from_shacl_url",
    "بريفيكسمابس_ينجيست_ينجيست_شاكل_فروم_وبو": "prefixmaps.ingest.ingest_shacl.from_obo",
    "بريفيكسمابس_ينجيست_ينجيست_لينكمل_فروم_سيمويب_كوراتيد": "prefixmaps.ingest.ingest_linkml.from_semweb_curated",
    "بريفيكسمابس_ينجيست_ينجيست_لينكمل_فروم_لينكمل": "prefixmaps.ingest.ingest_linkml.from_linkml",
    "بريفيكسمابس_ينجيست_ينجيست_لينكمل_فروم_لينكمل_ملف": "prefixmaps.ingest.ingest_linkml.from_linkml_file",
    "بريفيكسمابس_ينجيست_ينجيست_لينكمل_فروم_لينكمل_ورل": "prefixmaps.ingest.ingest_linkml.from_linkml_url",
    "بريفيكسمابس_ينجيست_ينجيست_و_3_يد_فروم_و_3_يد": "prefixmaps.ingest.ingest_w3id.from_w3id",
    "بريفيكسمابس_يو_بارسير_حمّل_كونتيكست": "prefixmaps.io.parser.load_context",
    "بريفيكسمابس_يو_بارسير_حمّل_كونتيكستس_ميتا": "prefixmaps.io.parser.load_contexts_meta",
    "بريفيكسمابس_يو_بارسير_حمّل_كونفيرتير": "prefixmaps.io.parser.load_converter",
    "بريفيكسمابس_يو_بارسير_حمّل_مولتي_كونتيكست": "prefixmaps.io.parser.load_multi_context",
    "بريفيكسمابس_يو_بارسير_كونتيكست_فروم_ملف": "prefixmaps.io.parser.context_from_file",
    "بريفيكسمابس_يو_بارسير_كونتيكست_مسار": "prefixmaps.io.parser.context_path",
    "بريفيكسمابس_يو_وريتير_كونتيكست_إلى_ملف": "prefixmaps.io.writer.context_to_file",
}

PREFIXMAPS_CONSTS = {
    "بريفيكسمابس_ينجيست_ينجيست_بيوبورتال_كوراتيد_PATH": "prefixmaps.ingest.ingest_bioportal.CURATED_PATH",
    "بريفيكسمابس_ينجيست_ينجيست_جسونلد_AT_كونتيكست": "prefixmaps.ingest.ingest_jsonld.AT_CONTEXT",
    "بريفيكسمابس_ينجيست_ينجيست_جو_URL": "prefixmaps.ingest.ingest_go.URL",
    "بريفيكسمابس_ينجيست_ينجيست_و_3_يد_API_LIST_CALL": "prefixmaps.ingest.ingest_w3id.API_LIST_CALL",
}

IMPORT_MODULES = ['prefixmaps', 'prefixmaps.datamodel.context', 'prefixmaps.ingest.etl_runner', 'prefixmaps.ingest.ingest_bioportal', 'prefixmaps.ingest.ingest_bioregistry', 'prefixmaps.ingest.ingest_go', 'prefixmaps.ingest.ingest_jsonld', 'prefixmaps.ingest.ingest_linkml', 'prefixmaps.ingest.ingest_shacl', 'prefixmaps.ingest.ingest_w3id', 'prefixmaps.io.parser', 'prefixmaps.io.writer']
IMPORT_CHECK = r"(?<![\w.])(?:prefixmaps)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREFIXMAPS_HELP = [
    "# prefixmaps - مكتبة prefixmaps للغة APL",
]

_PREFIXMAPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prefixmaps_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREFIXMAPS_CONSTS:
        return PREFIXMAPS_CONSTS[word]
    if word in PREFIXMAPS_FUNCS:
        return PREFIXMAPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREFIXMAPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREFIXMAPS_TOKEN.sub(_prefixmaps_replace, text)
