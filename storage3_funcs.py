"""مولّد تلقائياً — مكتبة storage3 لـ APL.

مكتبة storage3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية storage3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STORAGE3_FUNCS = {
    "ستوراج_3_أنواع_URL_خيارات": "storage3.types.URLOptions",
    "ستوراج_3_أنواع_أساس_بوكيت": "storage3.types.BaseBucket",
    "ستوراج_3_أنواع_إنشاء_سيجنيد_UR_لس_خيارات": "storage3.types.CreateSignedURLsOptions",
    "ستوراج_3_أنواع_إنشاء_سيجنيد_وبلود_ورل_خيارات": "storage3.types.CreateSignedUploadUrlOptions",
    "ستوراج_3_أنواع_إنشاء_سيجنيد_ورل_ريسبونس": "storage3.types.CreateSignedUrlResponse",
    "ستوراج_3_أنواع_إنشاء_ور_حدّث_بوكيت_خيارات": "storage3.types.CreateOrUpdateBucketOptions",
    "ستوراج_3_أنواع_اناليتيكس_بوكيت": "storage3.types.AnalyticsBucket",
    "ستوراج_3_أنواع_اناليتيكس_بوكيت_احذف_ريسبونس": "storage3.types.AnalyticsBucketDeleteResponse",
    "ستوراج_3_أنواع_ترانسفورم_إلى_قاموس": "storage3.types.transform_to_dict",
    "ستوراج_3_أنواع_ترانسفورم_خيارات": "storage3.types.TransformOptions",
    "ستوراج_3_أنواع_جلب_فيكتور_بوكيت_ريسبونس": "storage3.types.GetVectorBucketResponse",
    "ستوراج_3_أنواع_جلب_فيكتور_فهرس_ريسبونس": "storage3.types.GetVectorIndexResponse",
    "ستوراج_3_أنواع_جلب_فيكتورس_ريسبونس": "storage3.types.GetVectorsResponse",
    "ستوراج_3_أنواع_دونلود_خيارات": "storage3.types.DownloadOptions",
    "ستوراج_3_أنواع_رتّب_حسب_V_2": "storage3.types.SortByV2",
    "ستوراج_3_أنواع_سيجنيد_وبلود_URL": "storage3.types.SignedUploadURL",
    "ستوراج_3_أنواع_سيجنيد_ورل_جسون_ريسبونس": "storage3.types.SignedUrlJsonResponse",
    "ستوراج_3_أنواع_سيجنيد_ورل_ريسبونس": "storage3.types.SignedUrlResponse",
    "ستوراج_3_أنواع_سيجنيد_ورلس_جسون_عنصر": "storage3.types.SignedUrlsJsonItem",
    "ستوراج_3_أنواع_سيرتش_V_2_خيارات": "storage3.types.SearchV2Options",
    "ستوراج_3_أنواع_سيرتش_V_2_فولدير": "storage3.types.SearchV2Folder",
    "ستوراج_3_أنواع_سيرتش_V_2_نتيجة": "storage3.types.SearchV2Result",
    "ستوراج_3_أنواع_سيرتش_V_2_وبجيكت": "storage3.types.SearchV2Object",
    "ستوراج_3_أنواع_فيكتور_بوكيت": "storage3.types.VectorBucket",
    "ستوراج_3_أنواع_فيكتور_بوكيت_ينكريبتيون_كونفيجوراتيون": "storage3.types.VectorBucketEncryptionConfiguration",
    "ستوراج_3_أنواع_فيكتور_بيانات": "storage3.types.VectorData",
    "ستوراج_3_أنواع_فيكتور_طابق": "storage3.types.VectorMatch",
    "ستوراج_3_أنواع_فيكتور_فهرس": "storage3.types.VectorIndex",
    "ستوراج_3_أنواع_فيكتور_وبجيكت": "storage3.types.VectorObject",
    "ستوراج_3_أنواع_قائمة_بوكيت_فيليس_خيارات": "storage3.types.ListBucketFilesOptions",
    "ستوراج_3_أنواع_قائمة_فيكتور_بوكيتس_ريسبونس": "storage3.types.ListVectorBucketsResponse",
    "ستوراج_3_أنواع_قائمة_فيكتور_بوكيتس_عنصر": "storage3.types.ListVectorBucketsItem",
    "ستوراج_3_أنواع_قائمة_فيكتور_ينديكسيس_ريسبونس": "storage3.types.ListVectorIndexesResponse",
    "ستوراج_3_أنواع_قائمة_فيكتورس_ريسبونس": "storage3.types.ListVectorsResponse",
    "ستوراج_3_أنواع_قائمة_ينديكسيس_خيارات": "storage3.types.ListIndexesOptions",
    "ستوراج_3_أنواع_قائمة_ينديكسيس_ريسبونس_عنصر": "storage3.types.ListIndexesResponseItem",
    "ستوراج_3_أنواع_كويري_فيكتورس_ريسبونس": "storage3.types.QueryVectorsResponse",
    "ستوراج_3_أنواع_ملف_خيارات": "storage3.types.FileOptions",
    "ستوراج_3_أنواع_ميتاداتا_كونفيجوراتيون": "storage3.types.MetadataConfiguration",
    "ستوراج_3_أنواع_وبلود_بيانات": "storage3.types.UploadData",
    "ستوراج_3_أنواع_وبلود_ريسبونس": "storage3.types.UploadResponse",
    "ستوراج_3_أنواع_وبلود_ريسبونس_قاموس": "storage3.types.UploadResponse.dict",
    "ستوراج_3_أنواع_وبلود_سيجنيد_ورل_ملف_خيارات": "storage3.types.UploadSignedUrlFileOptions",
    "ستوراج_3_إنشاء_كلينت": "storage3.create_client",
    "ستوراج_3_وتيلس_تزامن_كلينت": "storage3.utils.SyncClient",
    "ستوراج_3_وتيلس_تزامن_كلينت_اكلوس": "storage3.utils.SyncClient.aclose",
    "ستوراج_3_وتيلس_ستوراج_استثناء": "storage3.utils.StorageException",
    "ستوراج_3_يكسيبتيونس_ستوراج_ابي_خطأ": "storage3.exceptions.StorageApiError",
    "ستوراج_3_يكسيبتيونس_ستوراج_ابي_خطأ_إلى_قاموس": "storage3.exceptions.StorageApiError.to_dict",
    "ستوراج_3_يكسيبتيونس_ستوراج_ابي_خطأ_قاموس": "storage3.exceptions.StorageApiErrorDict",
    "ستوراج_3_يكسيبتيونس_فيكتور_بوكيت_استثناء": "storage3.exceptions.VectorBucketException",
    "ستوراج_3_يكسيبتيونس_فيكتور_بوكيت_خطأ_ميساج": "storage3.exceptions.VectorBucketErrorMessage",
}

STORAGE3_CONSTS = {
    "ستوراج_3_افتراضي_مهلة": "storage3.DEFAULT_TIMEOUT",
    "ستوراج_3_كونستانتس_افتراضي_مهلة": "storage3.constants.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['storage3', 'storage3.constants', 'storage3.exceptions', 'storage3.types', 'storage3.utils']
IMPORT_CHECK = r"(?<![\w.])(?:storage3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STORAGE3_HELP = [
    "# storage3 - مكتبة storage3 للغة APL",
]

_STORAGE3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _storage3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STORAGE3_CONSTS:
        return STORAGE3_CONSTS[word]
    if word in STORAGE3_FUNCS:
        return STORAGE3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STORAGE3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STORAGE3_TOKEN.sub(_storage3_replace, text)
