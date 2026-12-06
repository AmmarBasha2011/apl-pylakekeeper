"""مولّد تلقائياً — مكتبة pylakekeeper لـ APL.

مكتبة pylakekeeper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylakekeeper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLAKEKEEPER_FUNCS = {
    "بيلاكيكيبير_اجينتس_سكيلس_بارس_فرونتماتير": "pylakekeeper.agents.skills.parse_frontmatter",
    "بيلاكيكيبير_اجينتس_سكيلس_بروبوسيد_سكيل": "pylakekeeper.agents.skills.ProposedSkill",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل": "pylakekeeper.agents.skills.Skill",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_بروبيرتيس": "pylakekeeper.agents.skills.skill_properties",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور": "pylakekeeper.agents.skills.SkillStore",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_ابروف": "pylakekeeper.agents.skills.SkillStore.approve",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_اقرأ_بروبوسيد": "pylakekeeper.agents.skills.SkillStore.read_proposed",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_بروبوس": "pylakekeeper.agents.skills.SkillStore.propose",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_حمّل": "pylakekeeper.agents.skills.SkillStore.load",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_حمّل_كل": "pylakekeeper.agents.skills.SkillStore.load_all",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_ريجيكت": "pylakekeeper.agents.skills.SkillStore.reject",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_ريفوك": "pylakekeeper.agents.skills.SkillStore.revoke",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_قائمة": "pylakekeeper.agents.skills.SkillStore.list",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_قائمة_بروبوسيد": "pylakekeeper.agents.skills.SkillStore.list_proposed",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_قائمة_ريجيكتيد": "pylakekeeper.agents.skills.SkillStore.list_rejected",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_ستور_ينسور_تابليس": "pylakekeeper.agents.skills.SkillStore.ensure_tables",
    "بيلاكيكيبير_اجينتس_سكيلس_سكيل_نوت_فاوند": "pylakekeeper.agents.skills.SkillNotFound",
    "بيلاكيكيبير_اجينتس_سكيلس_فورمات_فرونتماتير": "pylakekeeper.agents.skills.format_frontmatter",
    "بيلاكيكيبير_اجينتس_سكيلس_فيرسيون_من": "pylakekeeper.agents.skills.version_of",
    "بيلاكيكيبير_اجينتس_سكيلس_مسار_ساف": "pylakekeeper.agents.skills.path_safe",
    "بيلاكيكيبير_اجينتس_ميموري_ميموري_ستور": "pylakekeeper.agents.memory.MemoryStore",
    "بيلاكيكيبير_اجينتس_ميموري_ميموري_ستور_احذف": "pylakekeeper.agents.memory.MemoryStore.delete",
    "بيلاكيكيبير_اجينتس_ميموري_ميموري_ستور_بوت": "pylakekeeper.agents.memory.MemoryStore.put",
    "بيلاكيكيبير_اجينتس_ميموري_ميموري_ستور_جلب": "pylakekeeper.agents.memory.MemoryStore.get",
    "بيلاكيكيبير_اجينتس_ميموري_ميموري_ستور_سيرتش": "pylakekeeper.agents.memory.MemoryStore.search",
    "بيلاكيكيبير_اجينتس_ميموري_ميموري_ستور_سيرتش_كثير": "pylakekeeper.agents.memory.MemoryStore.search_many",
    "بيلاكيكيبير_اجينتس_ميموري_ميموري_ستور_قائمة": "pylakekeeper.agents.memory.MemoryStore.list",
    "بيلاكيكيبير_اجينتس_ميموري_ميموري_ستور_ينسور_تابليس": "pylakekeeper.agents.memory.MemoryStore.ensure_tables",
    "بيلاكيكيبير_اجينتس_ميموري_ميموري_هيت": "pylakekeeper.agents.memory.MemoryHit",
    "بيلاكيكيبير_اوث_اوث": "pylakekeeper.auth.Auth",
    "بيلاكيكيبير_اوث_اوث_اوث_هيدير": "pylakekeeper.auth.Auth.auth_header",
    "بيلاكيكيبير_اوث_اوث_ينفاليدات": "pylakekeeper.auth.Auth.invalidate",
    "بيلاكيكيبير_اوث_اوثوريزاتيون_كود_فلو": "pylakekeeper.auth.AuthorizationCodeFlow",
    "بيلاكيكيبير_اوث_ديفيك_كود_برومبت": "pylakekeeper.auth.DeviceCodePrompt",
    "بيلاكيكيبير_اوث_ديفيك_كود_فلو": "pylakekeeper.auth.DeviceCodeFlow",
    "بيلاكيكيبير_اوث_ستاتيك_توكين": "pylakekeeper.auth.StaticToken",
    "بيلاكيكيبير_اوث_ستاتيك_توكين_اوث_هيدير": "pylakekeeper.auth.StaticToken.auth_header",
    "بيلاكيكيبير_اوث_كلينت_كريدينتيالس": "pylakekeeper.auth.ClientCredentials",
    "بيلاكيكيبير_اوث_كلينت_كريدينتيالس_اوث_هيدير": "pylakekeeper.auth.ClientCredentials.auth_header",
    "بيلاكيكيبير_اوث_كلينت_كريدينتيالس_ينفاليدات": "pylakekeeper.auth.ClientCredentials.invalidate",
    "بيلاكيكيبير_ترانسبورت_ترانسبورت": "pylakekeeper.transport.Transport",
    "بيلاكيكيبير_ترانسبورت_ترانسبورت_أغلق": "pylakekeeper.transport.Transport.close",
    "بيلاكيكيبير_ترانسبورت_ترانسبورت_ريكويست": "pylakekeeper.transport.Transport.request",
    "بيلاكيكيبير_جينيريك_تابليس_جينيريك_تابليس": "pylakekeeper.generic_tables.GenericTables",
    "بيلاكيكيبير_جينيريك_تابليس_جينيريك_تابليس_أسقط": "pylakekeeper.generic_tables.GenericTables.drop",
    "بيلاكيكيبير_جينيريك_تابليس_جينيريك_تابليس_إنشاء": "pylakekeeper.generic_tables.GenericTables.create",
    "بيلاكيكيبير_جينيريك_تابليس_جينيريك_تابليس_حمّل": "pylakekeeper.generic_tables.GenericTables.load",
    "بيلاكيكيبير_جينيريك_تابليس_جينيريك_تابليس_قائمة": "pylakekeeper.generic_tables.GenericTables.list",
    "بيلاكيكيبير_فورماتس_جينيريك_تابل_فورمات": "pylakekeeper.formats.GenericTableFormat",
    "بيلاكيكيبير_فورماتس_نورماليز_فورمات": "pylakekeeper.formats.normalize_format",
    "بيلاكيكيبير_كلينت_كلينت": "pylakekeeper.client.Client",
    "بيلاكيكيبير_كلينت_كلينت_أغلق": "pylakekeeper.client.Client.close",
    "بيلاكيكيبير_كلينت_كلينت_وهومي": "pylakekeeper.client.Client.whoami",
    "بيلاكيكيبير_كلينت_كلينت_يسيبيرج_كاتالوج": "pylakekeeper.client.Client.iceberg_catalog",
    "بيلاكيكيبير_لانك_يسيبيرج_كريدس_إلى_فسبيك": "pylakekeeper.lance.iceberg_creds_to_fsspec",
    "بيلاكيكيبير_لانك_يسيبيرج_كريدس_إلى_لانك": "pylakekeeper.lance.iceberg_creds_to_lance",
    "بيلاكيكيبير_موديلس_جينيريك_تابل_بيانات": "pylakekeeper.models.GenericTableData",
    "بيلاكيكيبير_موديلس_جينيريك_تابل_يدينتيفير": "pylakekeeper.models.GenericTableIdentifier",
    "بيلاكيكيبير_موديلس_حمّل_جينيريك_تابل_ريسبونس": "pylakekeeper.models.LoadGenericTableResponse",
    "بيلاكيكيبير_موديلس_حمّل_جينيريك_تابل_ريسبونس_وبجيكتس": "pylakekeeper.models.LoadGenericTableResponse.objects",
    "بيلاكيكيبير_موديلس_حمّل_جينيريك_تابل_ريسبونس_ينتهي_ويثين": "pylakekeeper.models.LoadGenericTableResponse.expires_within",
    "بيلاكيكيبير_موديلس_ستوراج_كريدينتيال": "pylakekeeper.models.StorageCredential",
    "بيلاكيكيبير_موديلس_قائمة_جينيريك_تابليس_ريسبونس": "pylakekeeper.models.ListGenericTablesResponse",
    "بيلاكيكيبير_وبجيكتس_وبجيكت_ستور": "pylakekeeper.objects.ObjectStore",
    "بيلاكيكيبير_وبجيكتس_وبجيكت_ستور_احذف": "pylakekeeper.objects.ObjectStore.delete",
    "بيلاكيكيبير_وبجيكتس_وبجيكت_ستور_بوت": "pylakekeeper.objects.ObjectStore.put",
    "بيلاكيكيبير_وبجيكتس_وبجيكت_ستور_جلب": "pylakekeeper.objects.ObjectStore.get",
    "بيلاكيكيبير_وبجيكتس_وبجيكت_ستور_فور": "pylakekeeper.objects.object_store_for",
    "بيلاكيكيبير_وبجيكتس_وبجيكت_ستور_قائمة": "pylakekeeper.objects.ObjectStore.list",
    "بيلاكيكيبير_ورل_اربط_ناميسباك": "pylakekeeper.url.join_namespace",
    "بيلاكيكيبير_ورل_بارس_ناميسباك": "pylakekeeper.url.parse_namespace",
    "بيلاكيكيبير_ورل_ينكود_ناميسباك": "pylakekeeper.url.encode_namespace",
    "بيلاكيكيبير_يرورس_إعداد_خطأ": "pylakekeeper.errors.ConfigError",
    "بيلاكيكيبير_يرورس_اوث_خطأ": "pylakekeeper.errors.AuthError",
    "بيلاكيكيبير_يرورس_كونفليكت_خطأ": "pylakekeeper.errors.ConflictError",
    "بيلاكيكيبير_يرورس_لاكيكيبير_HTTP_خطأ": "pylakekeeper.errors.LakekeeperHTTPError",
    "بيلاكيكيبير_يرورس_لاكيكيبير_خطأ": "pylakekeeper.errors.LakekeeperError",
    "بيلاكيكيبير_يرورس_نوت_فاوند_خطأ": "pylakekeeper.errors.NotFoundError",
    "بيلاكيكيبير_يرورس_هتب_خطأ_فور": "pylakekeeper.errors.http_error_for",
}

PYLAKEKEEPER_CONSTS = {
    "بيلاكيكيبير_اجينتس_PROP_يمبيدينج_DIM": "pylakekeeper.agents.PROP_EMBEDDING_DIM",
    "بيلاكيكيبير_اجينتس_PROP_يمبيدينج_MODEL": "pylakekeeper.agents.PROP_EMBEDDING_MODEL",
    "بيلاكيكيبير_اجينتس_ميموري_PROP_يمبيدينج_DIM": "pylakekeeper.agents.memory.PROP_EMBEDDING_DIM",
    "بيلاكيكيبير_اجينتس_ميموري_PROP_يمبيدينج_MODEL": "pylakekeeper.agents.memory.PROP_EMBEDDING_MODEL",
    "بيلاكيكيبير_اجينتس_ميموري_TYPE_تشيكينج": "pylakekeeper.agents.memory.TYPE_CHECKING",
    "بيلاكيكيبير_فورماتس_جينيريك_تابل_فورمات_DELTA": "pylakekeeper.formats.GenericTableFormat.DELTA",
    "بيلاكيكيبير_فورماتس_جينيريك_تابل_فورمات_LANCE": "pylakekeeper.formats.GenericTableFormat.LANCE",
    "بيلاكيكيبير_فورماتس_جينيريك_تابل_فورمات_بيمون": "pylakekeeper.formats.GenericTableFormat.PAIMON",
    "بيلاكيكيبير_فورماتس_جينيريك_تابل_فورمات_داتاسيت": "pylakekeeper.formats.GenericTableFormat.DATASET",
    "بيلاكيكيبير_فورماتس_جينيريك_تابل_فورمات_فورتيكس": "pylakekeeper.formats.GenericTableFormat.VORTEX",
    "بيلاكيكيبير_كلينت_TYPE_تشيكينج": "pylakekeeper.client.TYPE_CHECKING",
    "بيلاكيكيبير_ورل_ناميسباك_سيباراتور": "pylakekeeper.url.NAMESPACE_SEPARATOR",
}

IMPORT_MODULES = ['pylakekeeper', 'pylakekeeper.agents', 'pylakekeeper.agents.memory', 'pylakekeeper.agents.skills', 'pylakekeeper.auth', 'pylakekeeper.client', 'pylakekeeper.errors', 'pylakekeeper.formats', 'pylakekeeper.generic_tables', 'pylakekeeper.lance', 'pylakekeeper.models', 'pylakekeeper.objects', 'pylakekeeper.transport', 'pylakekeeper.url']
IMPORT_CHECK = r"(?<![\w.])(?:pylakekeeper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLAKEKEEPER_HELP = [
    "# pylakekeeper - مكتبة pylakekeeper للغة APL",
]

_PYLAKEKEEPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylakekeeper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLAKEKEEPER_CONSTS:
        return PYLAKEKEEPER_CONSTS[word]
    if word in PYLAKEKEEPER_FUNCS:
        return PYLAKEKEEPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLAKEKEEPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLAKEKEEPER_TOKEN.sub(_pylakekeeper_replace, text)
