Last updated: 2026-12-07

# مكتبة momepy للغة APL

مكتبة momepy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `momepy`.

## التثبيت

```
عمار مكتبة تحميل momepy
```

أو من داخل مشروعك:

```apl
استورد momepy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `momepy`، فلازم تكون متسطبة:

```
pip install momepy
```

## الكلمات اللي بتضيفها

**114 عنصراً عربياً** (الدوال: 111، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موميبي_بريبروسيسينج_أغلق_جابس` | `momepy.preprocessing.close_gaps` | دالة |
| `موميبي_بريبروسيسينج_احذف_خطأ_نوديس` | `momepy.preprocessing.remove_false_nodes` | دالة |
| `موميبي_بريبروسيسينج_بريبروسيس` | `momepy.preprocessing.preprocess` | دالة |
| `موميبي_بريبروسيسينج_تشيك_تيسيلاتيون_ينبوت` | `momepy.preprocessing.CheckTessellationInput` | دالة |
| `موميبي_بريبروسيسينج_راونداباوت_سيمبليفيكاتيون` | `momepy.preprocessing.roundabout_simplification` | دالة |
| `موميبي_بريبروسيسينج_فاك_ارتيفاكتس` | `momepy.preprocessing.FaceArtifacts` | دالة |
| `موميبي_بريبروسيسينج_كونسوليدات_ينتيرسيكتيونس` | `momepy.preprocessing.consolidate_intersections` | دالة |
| `موميبي_بريبروسيسينج_مدّد_أسطر` | `momepy.preprocessing.extend_lines` | دالة |
| `موميبي_جراف_بروبورتيون` | `momepy.graph.proportion` | دالة |
| `موميبي_جراف_بيتوينيس_سينتراليتي` | `momepy.graph.betweenness_centrality` | دالة |
| `موميبي_جراف_جاما` | `momepy.graph.gamma` | دالة |
| `موميبي_جراف_ستريغتنيس_سينتراليتي` | `momepy.graph.straightness_centrality` | دالة |
| `موميبي_جراف_سوبجراف` | `momepy.graph.subgraph` | دالة |
| `موميبي_جراف_سيكلوماتيك` | `momepy.graph.cyclomatic` | دالة |
| `موميبي_جراف_كدس_طول` | `momepy.graph.cds_length` | دالة |
| `موميبي_جراف_كلوستيرينج` | `momepy.graph.clustering` | دالة |
| `موميبي_جراف_كلوسينيس_سينتراليتي` | `momepy.graph.closeness_centrality` | دالة |
| `موميبي_جراف_متوسط_نود_ديجري` | `momepy.graph.mean_node_degree` | دالة |
| `موميبي_جراف_متوسط_نود_ديست` | `momepy.graph.mean_node_dist` | دالة |
| `موميبي_جراف_متوسط_نوديس` | `momepy.graph.mean_nodes` | دالة |
| `موميبي_جراف_ميشيدنيس` | `momepy.graph.meshedness` | دالة |
| `موميبي_جراف_نود_ديجري` | `momepy.graph.node_degree` | دالة |
| `موميبي_جراف_نود_دينسيتي` | `momepy.graph.node_density` | دالة |
| `موميبي_جراف_يدج_نود_راتيو` | `momepy.graph.edge_node_ratio` | دالة |
| `موميبي_داتاسيتس_جلب_مسار` | `momepy.datasets.get_path` | دالة |
| `موميبي_ديستريبوتيون_اليجنمينت` | `momepy.distribution.Alignment` | دالة |
| `موميبي_ديستريبوتيون_بويلدينج_ادجاسينسي` | `momepy.distribution.BuildingAdjacency` | دالة |
| `موميبي_ديستريبوتيون_ستريت_اليجنمينت` | `momepy.distribution.StreetAlignment` | دالة |
| `موميبي_ديستريبوتيون_سيل_اليجنمينت` | `momepy.distribution.CellAlignment` | دالة |
| `موميبي_ديستريبوتيون_شاريد_والس` | `momepy.distribution.SharedWalls` | دالة |
| `موميبي_ديستريبوتيون_شاريد_والس_راتيو` | `momepy.distribution.SharedWallsRatio` | دالة |
| `موميبي_ديستريبوتيون_متوسط_ينتيربويلدينج_ديستانك` | `momepy.distribution.MeanInterbuildingDistance` | دالة |
| `موميبي_ديستريبوتيون_نيغبور_ديستانك` | `momepy.distribution.NeighborDistance` | دالة |
| `موميبي_ديستريبوتيون_نيغبورس` | `momepy.distribution.Neighbors` | دالة |
| `موميبي_ديستريبوتيون_نيغبورينج_ستريت_ورينتاتيون_ديفياتيون` | `momepy.distribution.NeighboringStreetOrientationDeviation` | دالة |
| `موميبي_ديستريبوتيون_ورينتاتيون` | `momepy.distribution.Orientation` | دالة |
| `موميبي_ديفيرسيتي_بيرسينتيليس` | `momepy.diversity.Percentiles` | دالة |
| `موميبي_ديفيرسيتي_ثيل` | `momepy.diversity.Theil` | دالة |
| `موميبي_ديفيرسيتي_جيني` | `momepy.diversity.Gini` | دالة |
| `موميبي_ديفيرسيتي_سيمبسون` | `momepy.diversity.Simpson` | دالة |
| `موميبي_ديفيرسيتي_سيمبسون_ديفيرسيتي` | `momepy.diversity.simpson_diversity` | دالة |
| `موميبي_ديفيرسيتي_شانون` | `momepy.diversity.Shannon` | دالة |
| `موميبي_ديفيرسيتي_شانون_ديفيرسيتي` | `momepy.diversity.shannon_diversity` | دالة |
| `موميبي_ديفيرسيتي_فريد` | `momepy.diversity.Unique` | دالة |
| `موميبي_ديفيرسيتي_مدى` | `momepy.diversity.Range` | دالة |
| `موميبي_ديمينسيون_اري` | `momepy.dimension.Area` | دالة |
| `موميبي_ديمينسيون_الأطول_اكسيس_طول` | `momepy.dimension.LongestAxisLength` | دالة |
| `موميبي_ديمينسيون_بيريميتير` | `momepy.dimension.Perimeter` | دالة |
| `موميبي_ديمينسيون_بيريميتير_وال` | `momepy.dimension.PerimeterWall` | دالة |
| `موميبي_ديمينسيون_ستريت_بروفيل` | `momepy.dimension.StreetProfile` | دالة |
| `موميبي_ديمينسيون_سيجمينتس_طول` | `momepy.dimension.SegmentsLength` | دالة |
| `موميبي_ديمينسيون_فلور_اري` | `momepy.dimension.FloorArea` | دالة |
| `موميبي_ديمينسيون_فولوم` | `momepy.dimension.Volume` | دالة |
| `موميبي_ديمينسيون_كاورتيارد_اري` | `momepy.dimension.CourtyardArea` | دالة |
| `موميبي_ديمينسيون_كوفيريد_اري` | `momepy.dimension.CoveredArea` | دالة |
| `موميبي_ديمينسيون_متوسط_تشاراكتير` | `momepy.dimension.AverageCharacter` | دالة |
| `موميبي_ديمينسيون_ويغتيد_تشاراكتير` | `momepy.dimension.WeightedCharacter` | دالة |
| `موميبي_ستريتسكاب_أسطر_انجل` | `momepy.streetscape.lines_angle` | دالة |
| `موميبي_ستريتسكاب_دوّر` | `momepy.streetscape.rotate` | دالة |
| `موميبي_ستريتسكاب_ستريتسكاب` | `momepy.streetscape.Streetscape` | دالة |
| `موميبي_ستريتسكاب_ستريتسكاب_بوينت_ليفيل` | `momepy.streetscape.Streetscape.point_level` | دالة |
| `موميبي_ستريتسكاب_ستريتسكاب_ستريت_ليفيل` | `momepy.streetscape.Streetscape.street_level` | دالة |
| `موميبي_ستريتسكاب_ستريتسكاب_كومبوت_بلوتس` | `momepy.streetscape.Streetscape.compute_plots` | دالة |
| `موميبي_ستريتسكاب_ستريتسكاب_كومبوت_سلوب` | `momepy.streetscape.Streetscape.compute_slope` | دالة |
| `موميبي_ستريتسكاب_مدّد_سطر_نهاية` | `momepy.streetscape.extend_line_end` | دالة |
| `موميبي_شاب_ريكتانجولاريتي` | `momepy.shape.Rectangularity` | دالة |
| `موميبي_شاب_سكوار_كومباكتنيس` | `momepy.shape.SquareCompactness` | دالة |
| `موميبي_شاب_سكوارينيس` | `momepy.shape.Squareness` | دالة |
| `موميبي_شاب_سيركولار_كومباكتنيس` | `momepy.shape.CircularCompactness` | دالة |
| `موميبي_شاب_سينترويد_كورنيرس` | `momepy.shape.CentroidCorners` | دالة |
| `موميبي_شاب_شاب_فهرس` | `momepy.shape.ShapeIndex` | دالة |
| `موميبي_شاب_فراكتال_ديمينسيون` | `momepy.shape.FractalDimension` | دالة |
| `موميبي_شاب_فورم_عامل` | `momepy.shape.FormFactor` | دالة |
| `موميبي_شاب_فولوم_فاكاد_راتيو` | `momepy.shape.VolumeFacadeRatio` | دالة |
| `موميبي_شاب_كاورتيارد_فهرس` | `momepy.shape.CourtyardIndex` | دالة |
| `موميبي_شاب_كورنيرس` | `momepy.shape.Corners` | دالة |
| `موميبي_شاب_كومباكتنيس_ويغتيد_اكسيس` | `momepy.shape.CompactnessWeightedAxis` | دالة |
| `موميبي_شاب_كونفيكسيتي` | `momepy.shape.Convexity` | دالة |
| `موميبي_شاب_لينيريتي` | `momepy.shape.Linearity` | دالة |
| `موميبي_شاب_يكويفالينت_ريكتانجولار_فهرس` | `momepy.shape.EquivalentRectangularIndex` | دالة |
| `موميبي_شاب_يلونجاتيون` | `momepy.shape.Elongation` | دالة |
| `موميبي_كونتينويتي_ستروك_اكسيس` | `momepy.continuity.stroke_access` | دالة |
| `موميبي_كونتينويتي_ستروك_سباسينج` | `momepy.continuity.stroke_spacing` | دالة |
| `موميبي_كونتينويتي_ستروك_كونيكتيفيتي` | `momepy.continuity.stroke_connectivity` | دالة |
| `موميبي_كونتينويتي_ستروك_ورثوجوناليتي` | `momepy.continuity.stroke_orthogonality` | دالة |
| `موميبي_كونتينويتي_كوينس_إلى_نكس` | `momepy.continuity.coins_to_nx` | دالة |
| `موميبي_كوينس_COINS` | `momepy.coins.COINS` | دالة |
| `موميبي_كوينس_COINS_ستروك_اتريبوت` | `momepy.coins.COINS.stroke_attribute` | دالة |
| `موميبي_كوينس_COINS_ستروك_جدف` | `momepy.coins.COINS.stroke_gdf` | دالة |
| `موميبي_وتيلس_جدف_إلى_نكس` | `momepy.utils.gdf_to_nx` | دالة |
| `موميبي_وتيلس_حد_مدى` | `momepy.utils.limit_range` | دالة |
| `موميبي_وتيلس_ديبريكاتيد` | `momepy.utils.deprecated` | دالة |
| `موميبي_وتيلس_ريموفيد` | `momepy.utils.removed` | دالة |
| `موميبي_وتيلس_فريد_يد` | `momepy.utils.unique_id` | دالة |
| `موميبي_وتيلس_نكس_إلى_جدف` | `momepy.utils.nx_to_gdf` | دالة |
| `موميبي_ويغتس_ديستانك_باند` | `momepy.weights.DistanceBand` | دالة |
| `موميبي_ويغتس_ديستانك_باند_فيتش_عناصر` | `momepy.weights.DistanceBand.fetch_items` | دالة |
| `موميبي_ويغتس_سو_هيغ` | `momepy.weights.sw_high` | دالة |
| `موميبي_يليمينتس_بلوكس` | `momepy.elements.Blocks` | دالة |
| `موميبي_يليمينتس_تيسيلاتيون` | `momepy.elements.Tessellation` | دالة |
| `موميبي_يليمينتس_جلب_نود_يد` | `momepy.elements.get_node_id` | دالة |
| `موميبي_يليمينتس_جلب_نيتورك_راتيو` | `momepy.elements.get_network_ratio` | دالة |
| `موميبي_يليمينتس_جلب_نيتورك_يد` | `momepy.elements.get_network_id` | دالة |
| `موميبي_يليمينتس_ينكلوسوريس` | `momepy.elements.enclosures` | دالة |
| `موميبي_ينتينسيتي_اري_راتيو` | `momepy.intensity.AreaRatio` | دالة |
| `موميبي_ينتينسيتي_بلوكس_عدد` | `momepy.intensity.BlocksCount` | دالة |
| `موميبي_ينتينسيتي_دينسيتي` | `momepy.intensity.Density` | دالة |
| `موميبي_ينتينسيتي_ريتشيد` | `momepy.intensity.Reached` | دالة |
| `موميبي_ينتينسيتي_عدد` | `momepy.intensity.Count` | دالة |
| `موميبي_ينتينسيتي_كاورتياردس` | `momepy.intensity.Courtyards` | دالة |
| `موميبي_ينتينسيتي_نود_دينسيتي` | `momepy.intensity.NodeDensity` | دالة |
| `موميبي_ديمينسيون_GPD_GE_10` | `momepy.dimension.GPD_GE_10` | ثابت |
| `موميبي_يليمينتس_GPD_GE_10` | `momepy.elements.GPD_GE_10` | ثابت |
| `موميبي_ينتينسيتي_GPD_GE_10` | `momepy.intensity.GPD_GE_10` | ثابت |
