Last updated: 2026-12-04

# مكتبة storage3 للغة APL

مكتبة storage3 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `storage3`.

## التثبيت

```
عمار مكتبة تحميل storage3
```

أو من داخل مشروعك:

```apl
استورد storage3
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `storage3`، فلازم تكون متسطبة:

```
pip install storage3
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 52، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستوراج_3_أنواع_URL_خيارات` | `storage3.types.URLOptions` | دالة |
| `ستوراج_3_أنواع_أساس_بوكيت` | `storage3.types.BaseBucket` | دالة |
| `ستوراج_3_أنواع_إنشاء_سيجنيد_UR_لس_خيارات` | `storage3.types.CreateSignedURLsOptions` | دالة |
| `ستوراج_3_أنواع_إنشاء_سيجنيد_وبلود_ورل_خيارات` | `storage3.types.CreateSignedUploadUrlOptions` | دالة |
| `ستوراج_3_أنواع_إنشاء_سيجنيد_ورل_ريسبونس` | `storage3.types.CreateSignedUrlResponse` | دالة |
| `ستوراج_3_أنواع_إنشاء_ور_حدّث_بوكيت_خيارات` | `storage3.types.CreateOrUpdateBucketOptions` | دالة |
| `ستوراج_3_أنواع_اناليتيكس_بوكيت` | `storage3.types.AnalyticsBucket` | دالة |
| `ستوراج_3_أنواع_اناليتيكس_بوكيت_احذف_ريسبونس` | `storage3.types.AnalyticsBucketDeleteResponse` | دالة |
| `ستوراج_3_أنواع_ترانسفورم_إلى_قاموس` | `storage3.types.transform_to_dict` | دالة |
| `ستوراج_3_أنواع_ترانسفورم_خيارات` | `storage3.types.TransformOptions` | دالة |
| `ستوراج_3_أنواع_جلب_فيكتور_بوكيت_ريسبونس` | `storage3.types.GetVectorBucketResponse` | دالة |
| `ستوراج_3_أنواع_جلب_فيكتور_فهرس_ريسبونس` | `storage3.types.GetVectorIndexResponse` | دالة |
| `ستوراج_3_أنواع_جلب_فيكتورس_ريسبونس` | `storage3.types.GetVectorsResponse` | دالة |
| `ستوراج_3_أنواع_دونلود_خيارات` | `storage3.types.DownloadOptions` | دالة |
| `ستوراج_3_أنواع_رتّب_حسب_V_2` | `storage3.types.SortByV2` | دالة |
| `ستوراج_3_أنواع_سيجنيد_وبلود_URL` | `storage3.types.SignedUploadURL` | دالة |
| `ستوراج_3_أنواع_سيجنيد_ورل_جسون_ريسبونس` | `storage3.types.SignedUrlJsonResponse` | دالة |
| `ستوراج_3_أنواع_سيجنيد_ورل_ريسبونس` | `storage3.types.SignedUrlResponse` | دالة |
| `ستوراج_3_أنواع_سيجنيد_ورلس_جسون_عنصر` | `storage3.types.SignedUrlsJsonItem` | دالة |
| `ستوراج_3_أنواع_سيرتش_V_2_خيارات` | `storage3.types.SearchV2Options` | دالة |
| `ستوراج_3_أنواع_سيرتش_V_2_فولدير` | `storage3.types.SearchV2Folder` | دالة |
| `ستوراج_3_أنواع_سيرتش_V_2_نتيجة` | `storage3.types.SearchV2Result` | دالة |
| `ستوراج_3_أنواع_سيرتش_V_2_وبجيكت` | `storage3.types.SearchV2Object` | دالة |
| `ستوراج_3_أنواع_فيكتور_بوكيت` | `storage3.types.VectorBucket` | دالة |
| `ستوراج_3_أنواع_فيكتور_بوكيت_ينكريبتيون_كونفيجوراتيون` | `storage3.types.VectorBucketEncryptionConfiguration` | دالة |
| `ستوراج_3_أنواع_فيكتور_بيانات` | `storage3.types.VectorData` | دالة |
| `ستوراج_3_أنواع_فيكتور_طابق` | `storage3.types.VectorMatch` | دالة |
| `ستوراج_3_أنواع_فيكتور_فهرس` | `storage3.types.VectorIndex` | دالة |
| `ستوراج_3_أنواع_فيكتور_وبجيكت` | `storage3.types.VectorObject` | دالة |
| `ستوراج_3_أنواع_قائمة_بوكيت_فيليس_خيارات` | `storage3.types.ListBucketFilesOptions` | دالة |
| `ستوراج_3_أنواع_قائمة_فيكتور_بوكيتس_ريسبونس` | `storage3.types.ListVectorBucketsResponse` | دالة |
| `ستوراج_3_أنواع_قائمة_فيكتور_بوكيتس_عنصر` | `storage3.types.ListVectorBucketsItem` | دالة |
| `ستوراج_3_أنواع_قائمة_فيكتور_ينديكسيس_ريسبونس` | `storage3.types.ListVectorIndexesResponse` | دالة |
| `ستوراج_3_أنواع_قائمة_فيكتورس_ريسبونس` | `storage3.types.ListVectorsResponse` | دالة |
| `ستوراج_3_أنواع_قائمة_ينديكسيس_خيارات` | `storage3.types.ListIndexesOptions` | دالة |
| `ستوراج_3_أنواع_قائمة_ينديكسيس_ريسبونس_عنصر` | `storage3.types.ListIndexesResponseItem` | دالة |
| `ستوراج_3_أنواع_كويري_فيكتورس_ريسبونس` | `storage3.types.QueryVectorsResponse` | دالة |
| `ستوراج_3_أنواع_ملف_خيارات` | `storage3.types.FileOptions` | دالة |
| `ستوراج_3_أنواع_ميتاداتا_كونفيجوراتيون` | `storage3.types.MetadataConfiguration` | دالة |
| `ستوراج_3_أنواع_وبلود_بيانات` | `storage3.types.UploadData` | دالة |
| `ستوراج_3_أنواع_وبلود_ريسبونس` | `storage3.types.UploadResponse` | دالة |
| `ستوراج_3_أنواع_وبلود_ريسبونس_قاموس` | `storage3.types.UploadResponse.dict` | دالة |
| `ستوراج_3_أنواع_وبلود_سيجنيد_ورل_ملف_خيارات` | `storage3.types.UploadSignedUrlFileOptions` | دالة |
| `ستوراج_3_إنشاء_كلينت` | `storage3.create_client` | دالة |
| `ستوراج_3_وتيلس_تزامن_كلينت` | `storage3.utils.SyncClient` | دالة |
| `ستوراج_3_وتيلس_تزامن_كلينت_اكلوس` | `storage3.utils.SyncClient.aclose` | دالة |
| `ستوراج_3_وتيلس_ستوراج_استثناء` | `storage3.utils.StorageException` | دالة |
| `ستوراج_3_يكسيبتيونس_ستوراج_ابي_خطأ` | `storage3.exceptions.StorageApiError` | دالة |
| `ستوراج_3_يكسيبتيونس_ستوراج_ابي_خطأ_إلى_قاموس` | `storage3.exceptions.StorageApiError.to_dict` | دالة |
| `ستوراج_3_يكسيبتيونس_ستوراج_ابي_خطأ_قاموس` | `storage3.exceptions.StorageApiErrorDict` | دالة |
| `ستوراج_3_يكسيبتيونس_فيكتور_بوكيت_استثناء` | `storage3.exceptions.VectorBucketException` | دالة |
| `ستوراج_3_يكسيبتيونس_فيكتور_بوكيت_خطأ_ميساج` | `storage3.exceptions.VectorBucketErrorMessage` | دالة |
| `ستوراج_3_افتراضي_مهلة` | `storage3.DEFAULT_TIMEOUT` | ثابت |
| `ستوراج_3_كونستانتس_افتراضي_مهلة` | `storage3.constants.DEFAULT_TIMEOUT` | ثابت |
