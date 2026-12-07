"""مولّد تلقائياً — مكتبة momepy لـ APL.

مكتبة momepy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية momepy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOMEPY_FUNCS = {
    "موميبي_بريبروسيسينج_أغلق_جابس": "momepy.preprocessing.close_gaps",
    "موميبي_بريبروسيسينج_احذف_خطأ_نوديس": "momepy.preprocessing.remove_false_nodes",
    "موميبي_بريبروسيسينج_بريبروسيس": "momepy.preprocessing.preprocess",
    "موميبي_بريبروسيسينج_تشيك_تيسيلاتيون_ينبوت": "momepy.preprocessing.CheckTessellationInput",
    "موميبي_بريبروسيسينج_راونداباوت_سيمبليفيكاتيون": "momepy.preprocessing.roundabout_simplification",
    "موميبي_بريبروسيسينج_فاك_ارتيفاكتس": "momepy.preprocessing.FaceArtifacts",
    "موميبي_بريبروسيسينج_كونسوليدات_ينتيرسيكتيونس": "momepy.preprocessing.consolidate_intersections",
    "موميبي_بريبروسيسينج_مدّد_أسطر": "momepy.preprocessing.extend_lines",
    "موميبي_جراف_بروبورتيون": "momepy.graph.proportion",
    "موميبي_جراف_بيتوينيس_سينتراليتي": "momepy.graph.betweenness_centrality",
    "موميبي_جراف_جاما": "momepy.graph.gamma",
    "موميبي_جراف_ستريغتنيس_سينتراليتي": "momepy.graph.straightness_centrality",
    "موميبي_جراف_سوبجراف": "momepy.graph.subgraph",
    "موميبي_جراف_سيكلوماتيك": "momepy.graph.cyclomatic",
    "موميبي_جراف_كدس_طول": "momepy.graph.cds_length",
    "موميبي_جراف_كلوستيرينج": "momepy.graph.clustering",
    "موميبي_جراف_كلوسينيس_سينتراليتي": "momepy.graph.closeness_centrality",
    "موميبي_جراف_متوسط_نود_ديجري": "momepy.graph.mean_node_degree",
    "موميبي_جراف_متوسط_نود_ديست": "momepy.graph.mean_node_dist",
    "موميبي_جراف_متوسط_نوديس": "momepy.graph.mean_nodes",
    "موميبي_جراف_ميشيدنيس": "momepy.graph.meshedness",
    "موميبي_جراف_نود_ديجري": "momepy.graph.node_degree",
    "موميبي_جراف_نود_دينسيتي": "momepy.graph.node_density",
    "موميبي_جراف_يدج_نود_راتيو": "momepy.graph.edge_node_ratio",
    "موميبي_داتاسيتس_جلب_مسار": "momepy.datasets.get_path",
    "موميبي_ديستريبوتيون_اليجنمينت": "momepy.distribution.Alignment",
    "موميبي_ديستريبوتيون_بويلدينج_ادجاسينسي": "momepy.distribution.BuildingAdjacency",
    "موميبي_ديستريبوتيون_ستريت_اليجنمينت": "momepy.distribution.StreetAlignment",
    "موميبي_ديستريبوتيون_سيل_اليجنمينت": "momepy.distribution.CellAlignment",
    "موميبي_ديستريبوتيون_شاريد_والس": "momepy.distribution.SharedWalls",
    "موميبي_ديستريبوتيون_شاريد_والس_راتيو": "momepy.distribution.SharedWallsRatio",
    "موميبي_ديستريبوتيون_متوسط_ينتيربويلدينج_ديستانك": "momepy.distribution.MeanInterbuildingDistance",
    "موميبي_ديستريبوتيون_نيغبور_ديستانك": "momepy.distribution.NeighborDistance",
    "موميبي_ديستريبوتيون_نيغبورس": "momepy.distribution.Neighbors",
    "موميبي_ديستريبوتيون_نيغبورينج_ستريت_ورينتاتيون_ديفياتيون": "momepy.distribution.NeighboringStreetOrientationDeviation",
    "موميبي_ديستريبوتيون_ورينتاتيون": "momepy.distribution.Orientation",
    "موميبي_ديفيرسيتي_بيرسينتيليس": "momepy.diversity.Percentiles",
    "موميبي_ديفيرسيتي_ثيل": "momepy.diversity.Theil",
    "موميبي_ديفيرسيتي_جيني": "momepy.diversity.Gini",
    "موميبي_ديفيرسيتي_سيمبسون": "momepy.diversity.Simpson",
    "موميبي_ديفيرسيتي_سيمبسون_ديفيرسيتي": "momepy.diversity.simpson_diversity",
    "موميبي_ديفيرسيتي_شانون": "momepy.diversity.Shannon",
    "موميبي_ديفيرسيتي_شانون_ديفيرسيتي": "momepy.diversity.shannon_diversity",
    "موميبي_ديفيرسيتي_فريد": "momepy.diversity.Unique",
    "موميبي_ديفيرسيتي_مدى": "momepy.diversity.Range",
    "موميبي_ديمينسيون_اري": "momepy.dimension.Area",
    "موميبي_ديمينسيون_الأطول_اكسيس_طول": "momepy.dimension.LongestAxisLength",
    "موميبي_ديمينسيون_بيريميتير": "momepy.dimension.Perimeter",
    "موميبي_ديمينسيون_بيريميتير_وال": "momepy.dimension.PerimeterWall",
    "موميبي_ديمينسيون_ستريت_بروفيل": "momepy.dimension.StreetProfile",
    "موميبي_ديمينسيون_سيجمينتس_طول": "momepy.dimension.SegmentsLength",
    "موميبي_ديمينسيون_فلور_اري": "momepy.dimension.FloorArea",
    "موميبي_ديمينسيون_فولوم": "momepy.dimension.Volume",
    "موميبي_ديمينسيون_كاورتيارد_اري": "momepy.dimension.CourtyardArea",
    "موميبي_ديمينسيون_كوفيريد_اري": "momepy.dimension.CoveredArea",
    "موميبي_ديمينسيون_متوسط_تشاراكتير": "momepy.dimension.AverageCharacter",
    "موميبي_ديمينسيون_ويغتيد_تشاراكتير": "momepy.dimension.WeightedCharacter",
    "موميبي_ستريتسكاب_أسطر_انجل": "momepy.streetscape.lines_angle",
    "موميبي_ستريتسكاب_دوّر": "momepy.streetscape.rotate",
    "موميبي_ستريتسكاب_ستريتسكاب": "momepy.streetscape.Streetscape",
    "موميبي_ستريتسكاب_ستريتسكاب_بوينت_ليفيل": "momepy.streetscape.Streetscape.point_level",
    "موميبي_ستريتسكاب_ستريتسكاب_ستريت_ليفيل": "momepy.streetscape.Streetscape.street_level",
    "موميبي_ستريتسكاب_ستريتسكاب_كومبوت_بلوتس": "momepy.streetscape.Streetscape.compute_plots",
    "موميبي_ستريتسكاب_ستريتسكاب_كومبوت_سلوب": "momepy.streetscape.Streetscape.compute_slope",
    "موميبي_ستريتسكاب_مدّد_سطر_نهاية": "momepy.streetscape.extend_line_end",
    "موميبي_شاب_ريكتانجولاريتي": "momepy.shape.Rectangularity",
    "موميبي_شاب_سكوار_كومباكتنيس": "momepy.shape.SquareCompactness",
    "موميبي_شاب_سكوارينيس": "momepy.shape.Squareness",
    "موميبي_شاب_سيركولار_كومباكتنيس": "momepy.shape.CircularCompactness",
    "موميبي_شاب_سينترويد_كورنيرس": "momepy.shape.CentroidCorners",
    "موميبي_شاب_شاب_فهرس": "momepy.shape.ShapeIndex",
    "موميبي_شاب_فراكتال_ديمينسيون": "momepy.shape.FractalDimension",
    "موميبي_شاب_فورم_عامل": "momepy.shape.FormFactor",
    "موميبي_شاب_فولوم_فاكاد_راتيو": "momepy.shape.VolumeFacadeRatio",
    "موميبي_شاب_كاورتيارد_فهرس": "momepy.shape.CourtyardIndex",
    "موميبي_شاب_كورنيرس": "momepy.shape.Corners",
    "موميبي_شاب_كومباكتنيس_ويغتيد_اكسيس": "momepy.shape.CompactnessWeightedAxis",
    "موميبي_شاب_كونفيكسيتي": "momepy.shape.Convexity",
    "موميبي_شاب_لينيريتي": "momepy.shape.Linearity",
    "موميبي_شاب_يكويفالينت_ريكتانجولار_فهرس": "momepy.shape.EquivalentRectangularIndex",
    "موميبي_شاب_يلونجاتيون": "momepy.shape.Elongation",
    "موميبي_كونتينويتي_ستروك_اكسيس": "momepy.continuity.stroke_access",
    "موميبي_كونتينويتي_ستروك_سباسينج": "momepy.continuity.stroke_spacing",
    "موميبي_كونتينويتي_ستروك_كونيكتيفيتي": "momepy.continuity.stroke_connectivity",
    "موميبي_كونتينويتي_ستروك_ورثوجوناليتي": "momepy.continuity.stroke_orthogonality",
    "موميبي_كونتينويتي_كوينس_إلى_نكس": "momepy.continuity.coins_to_nx",
    "موميبي_كوينس_COINS": "momepy.coins.COINS",
    "موميبي_كوينس_COINS_ستروك_اتريبوت": "momepy.coins.COINS.stroke_attribute",
    "موميبي_كوينس_COINS_ستروك_جدف": "momepy.coins.COINS.stroke_gdf",
    "موميبي_وتيلس_جدف_إلى_نكس": "momepy.utils.gdf_to_nx",
    "موميبي_وتيلس_حد_مدى": "momepy.utils.limit_range",
    "موميبي_وتيلس_ديبريكاتيد": "momepy.utils.deprecated",
    "موميبي_وتيلس_ريموفيد": "momepy.utils.removed",
    "موميبي_وتيلس_فريد_يد": "momepy.utils.unique_id",
    "موميبي_وتيلس_نكس_إلى_جدف": "momepy.utils.nx_to_gdf",
    "موميبي_ويغتس_ديستانك_باند": "momepy.weights.DistanceBand",
    "موميبي_ويغتس_ديستانك_باند_فيتش_عناصر": "momepy.weights.DistanceBand.fetch_items",
    "موميبي_ويغتس_سو_هيغ": "momepy.weights.sw_high",
    "موميبي_يليمينتس_بلوكس": "momepy.elements.Blocks",
    "موميبي_يليمينتس_تيسيلاتيون": "momepy.elements.Tessellation",
    "موميبي_يليمينتس_جلب_نود_يد": "momepy.elements.get_node_id",
    "موميبي_يليمينتس_جلب_نيتورك_راتيو": "momepy.elements.get_network_ratio",
    "موميبي_يليمينتس_جلب_نيتورك_يد": "momepy.elements.get_network_id",
    "موميبي_يليمينتس_ينكلوسوريس": "momepy.elements.enclosures",
    "موميبي_ينتينسيتي_اري_راتيو": "momepy.intensity.AreaRatio",
    "موميبي_ينتينسيتي_بلوكس_عدد": "momepy.intensity.BlocksCount",
    "موميبي_ينتينسيتي_دينسيتي": "momepy.intensity.Density",
    "موميبي_ينتينسيتي_ريتشيد": "momepy.intensity.Reached",
    "موميبي_ينتينسيتي_عدد": "momepy.intensity.Count",
    "موميبي_ينتينسيتي_كاورتياردس": "momepy.intensity.Courtyards",
    "موميبي_ينتينسيتي_نود_دينسيتي": "momepy.intensity.NodeDensity",
}

MOMEPY_CONSTS = {
    "موميبي_ديمينسيون_GPD_GE_10": "momepy.dimension.GPD_GE_10",
    "موميبي_يليمينتس_GPD_GE_10": "momepy.elements.GPD_GE_10",
    "موميبي_ينتينسيتي_GPD_GE_10": "momepy.intensity.GPD_GE_10",
}

IMPORT_MODULES = ['momepy', 'momepy.coins', 'momepy.continuity', 'momepy.datasets', 'momepy.dimension', 'momepy.distribution', 'momepy.diversity', 'momepy.elements', 'momepy.graph', 'momepy.intensity', 'momepy.preprocessing', 'momepy.shape', 'momepy.streetscape', 'momepy.utils', 'momepy.weights']
IMPORT_CHECK = r"(?<![\w.])(?:momepy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOMEPY_HELP = [
    "# momepy - مكتبة momepy للغة APL",
]

_MOMEPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _momepy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOMEPY_CONSTS:
        return MOMEPY_CONSTS[word]
    if word in MOMEPY_FUNCS:
        return MOMEPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOMEPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOMEPY_TOKEN.sub(_momepy_replace, text)
