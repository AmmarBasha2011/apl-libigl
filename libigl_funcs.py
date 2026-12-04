"""مولّد تلقائياً — مكتبة libigl لـ APL.

مكتبة igl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية igl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBIGL_FUNCS = {
    "يجل_بريديكاتيس_بيجل_بريديكاتيس_ورينتاتيون": "igl.predicates.pyigl_predicates.Orientation",
    "يجل_بيجل_كور_AABB": "igl.pyigl_core.AABB",
    "يجل_بيجل_كور_AABB_جد": "igl.pyigl_core.AABB.find",
    "يجل_بيجل_كور_AABB_سكواريد_ديستانك": "igl.pyigl_core.AABB.squared_distance",
    "يجل_بيجل_كور_AABB_ينتيرسيكت_ري": "igl.pyigl_core.AABB.intersect_ray",
    "يجل_بيجل_كور_AABB_ينتيرسيكت_ري_أول": "igl.pyigl_core.AABB.intersect_ray_first",
    "يجل_بيجل_كور_AABB_ينيت": "igl.pyigl_core.AABB.init",
    "يجل_بيجل_كور_ARAP_بيانات": "igl.pyigl_core.ARAPData",
    "يجل_بيجل_كور_ARAP_ينيرجي_نوع": "igl.pyigl_core.ARAPEnergyType",
    "يجل_بيجل_كور_SLIM_بيانات": "igl.pyigl_core.SLIMData",
    "يجل_بيجل_كور_أدنى_كواد_ويث_ثابت_بيانات": "igl.pyigl_core.min_quad_with_fixed_data",
    "يجل_بيجل_كور_بروش_نوع": "igl.pyigl_core.BrushType",
    "يجل_بيجل_كور_بير_فيرتيكس_نورمالس_ويغتينج_نوع": "igl.pyigl_core.PerVertexNormalsWeightingType",
    "يجل_بيجل_كور_بير_يدج_نورمالس_ويغتينج_نوع": "igl.pyigl_core.PerEdgeNormalsWeightingType",
    "يجل_بيجل_كور_سيجنيد_ديستانك_نوع": "igl.pyigl_core.SignedDistanceType",
    "يجل_بيجل_كور_فاست_ويندينج_رقم_BVH": "igl.pyigl_core.FastWindingNumberBVH",
    "يجل_بيجل_كور_فاست_ويندينج_رقم_BVH_ويندينج_رقم": "igl.pyigl_core.FastWindingNumberBVH.winding_number",
    "يجل_بيجل_كور_فاست_ويندينج_رقم_BVH_ينيت": "igl.pyigl_core.FastWindingNumberBVH.init",
    "يجل_بيجل_كور_كولور_طبّق_نوع": "igl.pyigl_core.ColorMapType",
    "يجل_بيجل_كور_مابينج_ينيرجي_نوع": "igl.pyigl_core.MappingEnergyType",
    "يجل_بيجل_كور_ماس_ماتريكس_نوع": "igl.pyigl_core.MassMatrixType",
    "يجل_بيجل_كور_ملف_ينكودينج": "igl.pyigl_core.FileEncoding",
    "يجل_بيجل_كور_هيت_جيوديسيكس_بيانات": "igl.pyigl_core.HeatGeodesicsData",
    "يجل_بيجل_كور_ورينتيد_باوندينج_بوكس_مينيميز_نوع": "igl.pyigl_core.OrientedBoundingBoxMinimizeType",
    "يجل_تريانجل_بيجل_ريستريكتيد_تريانجل_SCAF_بيانات": "igl.triangle.pyigl_restricted_triangle.SCAFData",
    "يجل_سبيكترا_بيجل_سبيكترا_يجس_نوع": "igl.spectra.pyigl_spectra.EigsType",
    "يجل_كوبيليفت_تيتجين_بيجل_كوبيليفت_تيتجين_CDT_بارام": "igl.copyleft.tetgen.pyigl_copyleft_tetgen.CDTParam",
    "يجل_يمبري_بيجل_يمبري_يمبري_ينتيرسيكتور": "igl.embree.pyigl_embree.EmbreeIntersector",
    "يجل_يمبري_بيجل_يمبري_يمبري_ينتيرسيكتور_ينتيرسيكت_ري": "igl.embree.pyigl_embree.EmbreeIntersector.intersectRay",
    "يجل_يمبري_بيجل_يمبري_يمبري_ينتيرسيكتور_ينتيرسيكت_ري_أول": "igl.embree.pyigl_embree.EmbreeIntersector.intersectRay_first",
    "يجل_يمبري_بيجل_يمبري_يمبري_ينتيرسيكتور_ينيت": "igl.embree.pyigl_embree.EmbreeIntersector.init",
}

LIBIGL_CONSTS = {
}

IMPORT_MODULES = ['igl', 'igl.copyleft.tetgen.pyigl_copyleft_tetgen', 'igl.embree.pyigl_embree', 'igl.predicates.pyigl_predicates', 'igl.pyigl_core', 'igl.spectra.pyigl_spectra', 'igl.triangle.pyigl_restricted_triangle']
IMPORT_CHECK = r"(?<![\w.])(?:igl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBIGL_HELP = [
    "# libigl - مكتبة igl للغة APL",
]

_LIBIGL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libigl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBIGL_CONSTS:
        return LIBIGL_CONSTS[word]
    if word in LIBIGL_FUNCS:
        return LIBIGL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBIGL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBIGL_TOKEN.sub(_libigl_replace, text)
