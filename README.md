Last updated: 2026-12-04

# مكتبة libigl للغة APL

مكتبة igl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `igl`.

## التثبيت

```
عمار مكتبة تحميل libigl
```

أو من داخل مشروعك:

```apl
استورد igl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `igl`، فلازم تكون متسطبة:

```
pip install libigl
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يجل_بريديكاتيس_بيجل_بريديكاتيس_ورينتاتيون` | `igl.predicates.pyigl_predicates.Orientation` | دالة |
| `يجل_بيجل_كور_AABB` | `igl.pyigl_core.AABB` | دالة |
| `يجل_بيجل_كور_AABB_جد` | `igl.pyigl_core.AABB.find` | دالة |
| `يجل_بيجل_كور_AABB_سكواريد_ديستانك` | `igl.pyigl_core.AABB.squared_distance` | دالة |
| `يجل_بيجل_كور_AABB_ينتيرسيكت_ري` | `igl.pyigl_core.AABB.intersect_ray` | دالة |
| `يجل_بيجل_كور_AABB_ينتيرسيكت_ري_أول` | `igl.pyigl_core.AABB.intersect_ray_first` | دالة |
| `يجل_بيجل_كور_AABB_ينيت` | `igl.pyigl_core.AABB.init` | دالة |
| `يجل_بيجل_كور_ARAP_بيانات` | `igl.pyigl_core.ARAPData` | دالة |
| `يجل_بيجل_كور_ARAP_ينيرجي_نوع` | `igl.pyigl_core.ARAPEnergyType` | دالة |
| `يجل_بيجل_كور_SLIM_بيانات` | `igl.pyigl_core.SLIMData` | دالة |
| `يجل_بيجل_كور_أدنى_كواد_ويث_ثابت_بيانات` | `igl.pyigl_core.min_quad_with_fixed_data` | دالة |
| `يجل_بيجل_كور_بروش_نوع` | `igl.pyigl_core.BrushType` | دالة |
| `يجل_بيجل_كور_بير_فيرتيكس_نورمالس_ويغتينج_نوع` | `igl.pyigl_core.PerVertexNormalsWeightingType` | دالة |
| `يجل_بيجل_كور_بير_يدج_نورمالس_ويغتينج_نوع` | `igl.pyigl_core.PerEdgeNormalsWeightingType` | دالة |
| `يجل_بيجل_كور_سيجنيد_ديستانك_نوع` | `igl.pyigl_core.SignedDistanceType` | دالة |
| `يجل_بيجل_كور_فاست_ويندينج_رقم_BVH` | `igl.pyigl_core.FastWindingNumberBVH` | دالة |
| `يجل_بيجل_كور_فاست_ويندينج_رقم_BVH_ويندينج_رقم` | `igl.pyigl_core.FastWindingNumberBVH.winding_number` | دالة |
| `يجل_بيجل_كور_فاست_ويندينج_رقم_BVH_ينيت` | `igl.pyigl_core.FastWindingNumberBVH.init` | دالة |
| `يجل_بيجل_كور_كولور_طبّق_نوع` | `igl.pyigl_core.ColorMapType` | دالة |
| `يجل_بيجل_كور_مابينج_ينيرجي_نوع` | `igl.pyigl_core.MappingEnergyType` | دالة |
| `يجل_بيجل_كور_ماس_ماتريكس_نوع` | `igl.pyigl_core.MassMatrixType` | دالة |
| `يجل_بيجل_كور_ملف_ينكودينج` | `igl.pyigl_core.FileEncoding` | دالة |
| `يجل_بيجل_كور_هيت_جيوديسيكس_بيانات` | `igl.pyigl_core.HeatGeodesicsData` | دالة |
| `يجل_بيجل_كور_ورينتيد_باوندينج_بوكس_مينيميز_نوع` | `igl.pyigl_core.OrientedBoundingBoxMinimizeType` | دالة |
| `يجل_تريانجل_بيجل_ريستريكتيد_تريانجل_SCAF_بيانات` | `igl.triangle.pyigl_restricted_triangle.SCAFData` | دالة |
| `يجل_سبيكترا_بيجل_سبيكترا_يجس_نوع` | `igl.spectra.pyigl_spectra.EigsType` | دالة |
| `يجل_كوبيليفت_تيتجين_بيجل_كوبيليفت_تيتجين_CDT_بارام` | `igl.copyleft.tetgen.pyigl_copyleft_tetgen.CDTParam` | دالة |
| `يجل_يمبري_بيجل_يمبري_يمبري_ينتيرسيكتور` | `igl.embree.pyigl_embree.EmbreeIntersector` | دالة |
| `يجل_يمبري_بيجل_يمبري_يمبري_ينتيرسيكتور_ينتيرسيكت_ري` | `igl.embree.pyigl_embree.EmbreeIntersector.intersectRay` | دالة |
| `يجل_يمبري_بيجل_يمبري_يمبري_ينتيرسيكتور_ينتيرسيكت_ري_أول` | `igl.embree.pyigl_embree.EmbreeIntersector.intersectRay_first` | دالة |
| `يجل_يمبري_بيجل_يمبري_يمبري_ينتيرسيكتور_ينيت` | `igl.embree.pyigl_embree.EmbreeIntersector.init` | دالة |
