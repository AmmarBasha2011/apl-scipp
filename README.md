Last updated: 2026-12-07

# مكتبة scipp للغة APL

مكتبة scipp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scipp`.

## التثبيت

```
عمار مكتبة تحميل scipp
```

أو من داخل مشروعك:

```apl
استورد scipp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scipp`، فلازم تكون متسطبة:

```
pip install scipp
```

## الكلمات اللي بتضيفها

**104 عنصراً عربياً** (الدوال: 99، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيب_بيانات_بيانات_كسي` | `scipp.data.data_xy` | دالة |
| `سيب_بيانات_بينيد_كس` | `scipp.data.binned_x` | دالة |
| `سيب_بيانات_بينيد_كسي` | `scipp.data.binned_xy` | دالة |
| `سيب_بيانات_تابل_كسيز` | `scipp.data.table_xyz` | دالة |
| `سيب_بيانات_جلب_مسار` | `scipp.data.get_path` | دالة |
| `سيب_بيانات_رهيسي_فلاريس` | `scipp.data.rhessi_flares` | دالة |
| `سيب_بيانات_فولكان_ستيل_سترين_بيانات` | `scipp.data.vulcan_steel_strain_data` | دالة |
| `سيب_بينينج_ماك_بينيد` | `scipp.binning.make_binned` | دالة |
| `سيب_بينينج_ماك_هيستوجراميد` | `scipp.binning.make_histogrammed` | دالة |
| `سيب_تسجيل_امسح_سجل_ويدجيت` | `scipp.logging.clear_log_widget` | دالة |
| `سيب_تسجيل_جلب_سجل_ويدجيت` | `scipp.logging.get_log_widget` | دالة |
| `سيب_تسجيل_جلب_لوجير` | `scipp.logging.get_logger` | دالة |
| `سيب_تسجيل_جلب_ويدجيت_هاندلير` | `scipp.logging.get_widget_handler` | دالة |
| `سيب_تسجيل_ديسبلي_لوجس` | `scipp.logging.display_logs` | دالة |
| `سيب_تسجيل_ماك_سجل_ويدجيت` | `scipp.logging.make_log_widget` | دالة |
| `سيب_تسجيل_ماك_ويدجيت_هاندلير` | `scipp.logging.make_widget_handler` | دالة |
| `سيب_تسجيل_ويدجيت_سجل_ريكورد` | `scipp.logging.WidgetLogRecord` | دالة |
| `سيب_تسجيل_ويدجيت_هاندلير` | `scipp.logging.WidgetHandler` | دالة |
| `سيب_تسجيل_ويدجيت_هاندلير_يميت` | `scipp.logging.WidgetHandler.emit` | دالة |
| `سيب_تيبينج_هل_سكالار` | `scipp.typing.is_scalar` | دالة |
| `سيب_تيبينج_يملك_تاريخ_ووقت_نوع` | `scipp.typing.has_datetime_type` | دالة |
| `سيب_تيبينج_يملك_فيكتور_نوع` | `scipp.typing.has_vector_type` | دالة |
| `سيب_تيبينج_يملك_نص_نوع` | `scipp.typing.has_string_type` | دالة |
| `سيب_تيبينج_يملك_نوميريك_نوع` | `scipp.typing.has_numeric_type` | دالة |
| `سيب_سباتيال_اس_فيكتورس` | `scipp.spatial.as_vectors` | دالة |
| `سيب_سباتيال_افين_ترانسفورم` | `scipp.spatial.affine_transform` | دالة |
| `سيب_سباتيال_افين_ترانسفورمس` | `scipp.spatial.affine_transforms` | دالة |
| `سيب_سباتيال_ترانسلاتيونس` | `scipp.spatial.translations` | دالة |
| `سيب_سباتيال_ترجمة` | `scipp.spatial.translation` | دالة |
| `سيب_سباتيال_روتاتيون` | `scipp.spatial.rotation` | دالة |
| `سيب_سباتيال_روتاتيون_اس_روتفيك` | `scipp.spatial.rotation_as_rotvec` | دالة |
| `سيب_سباتيال_روتاتيونس` | `scipp.spatial.rotations` | دالة |
| `سيب_سباتيال_روتاتيونس_فروم_روتفيكس` | `scipp.spatial.rotations_from_rotvecs` | دالة |
| `سيب_سباتيال_سكالينج_فروم_فيكتور` | `scipp.spatial.scaling_from_vector` | دالة |
| `سيب_سباتيال_سكالينجس_فروم_فيكتورس` | `scipp.spatial.scalings_from_vectors` | دالة |
| `سيب_سباتيال_لينير_ترانسفورم` | `scipp.spatial.linear_transform` | دالة |
| `سيب_سباتيال_لينير_ترانسفورمس` | `scipp.spatial.linear_transforms` | دالة |
| `سيب_سباتيال_ينف` | `scipp.spatial.inv` | دالة |
| `سيب_سفينكسيكست_اوتوبلوت_أضف_بلوت_ديريكتيفيس` | `scipp.sphinxext.autoplot.add_plot_directives` | دالة |
| `سيب_سفينكسيكست_اوتوبلوت_اوتوبلوت_ديسابل` | `scipp.sphinxext.autoplot.AutoplotDisable` | دالة |
| `سيب_سفينكسيكست_اوتوبلوت_اوتوبلوت_ديسابل_شغّل` | `scipp.sphinxext.autoplot.AutoplotDisable.run` | دالة |
| `سيب_سفينكسيكست_اوتوبلوت_سيتوب` | `scipp.sphinxext.autoplot.setup` | دالة |
| `سيب_سيبي_سيجنال_SOS` | `scipp.scipy.signal.SOS` | دالة |
| `سيب_سيبي_سيجنال_SOS_فيلتفيلت` | `scipp.scipy.signal.SOS.filtfilt` | دالة |
| `سيب_سيبي_سيجنال_بوتير` | `scipp.scipy.signal.butter` | دالة |
| `سيب_سيبي_سيجنال_جد_بيكس` | `scipp.scipy.signal.find_peaks` | دالة |
| `سيب_سيبي_سيجنال_سوسفيلتفيلت` | `scipp.scipy.signal.sosfiltfilt` | دالة |
| `سيب_سيبي_نديماج_جاوسيان_صفّي` | `scipp.scipy.ndimage.gaussian_filter` | دالة |
| `سيب_سيبي_وبتيميز_كورف_فيت` | `scipp.scipy.optimize.curve_fit` | دالة |
| `سيب_سيبي_ينتيجرات_ترابيزويد` | `scipp.scipy.integrate.trapezoid` | دالة |
| `سيب_سيبي_ينتيجرات_سيمبسون` | `scipp.scipy.integrate.simpson` | دالة |
| `سيب_سيبي_ينتيربولات_ينتيرب_1_د` | `scipp.scipy.interpolate.interp1d` | دالة |
| `سيب_سيرياليزاتيون_ديسيرياليز` | `scipp.serialization.deserialize` | دالة |
| `سيب_سيرياليزاتيون_سيرياليز` | `scipp.serialization.serialize` | دالة |
| `سيب_فورمات_فورماتير_فورمات_فاريابل` | `scipp.format.formatter.format_variable` | دالة |
| `سيب_فيسيبل_ديبريكاتيون_وارنينج` | `scipp.VisibleDeprecationWarning` | دالة |
| `سيب_كوردس_جراف_جراف` | `scipp.coords.graph.Graph` | دالة |
| `سيب_كوردس_جراف_جراف_بارينتس_من` | `scipp.coords.graph.Graph.parents_of` | دالة |
| `سيب_كوردس_جراف_جراف_تشيلدرين_من` | `scipp.coords.graph.Graph.children_of` | دالة |
| `سيب_كوردس_جراف_جراف_جراف_فور` | `scipp.coords.graph.Graph.graph_for` | دالة |
| `سيب_كوردس_جراف_جراف_شو` | `scipp.coords.graph.Graph.show` | دالة |
| `سيب_كوردس_جراف_جراف_عناصر` | `scipp.coords.graph.Graph.items` | دالة |
| `سيب_كوردس_جراف_جراف_نوديس` | `scipp.coords.graph.Graph.nodes` | دالة |
| `سيب_كوردس_جراف_جراف_نوديس_توبولوجيكالي` | `scipp.coords.graph.Graph.nodes_topologically` | دالة |
| `سيب_كوردس_جراف_رول_تسلسل` | `scipp.coords.graph.rule_sequence` | دالة |
| `سيب_كوردس_خيارات_خيارات` | `scipp.coords.options.Options` | دالة |
| `سيب_كوردس_رول_رول` | `scipp.coords.rule.Rule` | دالة |
| `سيب_كوردس_رول_رول_اوتبوت_ناميس` | `scipp.coords.rule.rule_output_names` | دالة |
| `سيب_كوردس_رول_روليس_من_نوع` | `scipp.coords.rule.rules_of_type` | دالة |
| `سيب_كوردس_رول_رينام_رول` | `scipp.coords.rule.RenameRule` | دالة |
| `سيب_كوردس_رول_فيتش_رول` | `scipp.coords.rule.FetchRule` | دالة |
| `سيب_كوردس_رول_كومبوت_رول` | `scipp.coords.rule.ComputeRule` | دالة |
| `سيب_كوردس_كورد_تابل_كورد_تابل` | `scipp.coords.coord_table.CoordTable` | دالة |
| `سيب_كوردس_كورد_تابل_كورد_تابل_أضف` | `scipp.coords.coord_table.CoordTable.add` | دالة |
| `سيب_كوردس_كورد_تابل_كورد_تابل_إجمالي_وساجيس` | `scipp.coords.coord_table.CoordTable.total_usages` | دالة |
| `سيب_كوردس_كورد_تابل_كورد_تابل_استهلك` | `scipp.coords.coord_table.CoordTable.consume` | دالة |
| `سيب_كوردس_كورد_تابل_كورد_تابل_عناصر` | `scipp.coords.coord_table.CoordTable.items` | دالة |
| `سيب_كوردس_كورد_كورد` | `scipp.coords.coord.Coord` | دالة |
| `سيب_كوردس_كورد_كورد_وس` | `scipp.coords.coord.Coord.use` | دالة |
| `سيب_كوردس_كورد_كورد_يملك_ديم` | `scipp.coords.coord.Coord.has_dim` | دالة |
| `سيب_كومبات_بانداس_كومبات_بارس_براكيت_هيدير` | `scipp.compat.pandas_compat.parse_bracket_header` | دالة |
| `سيب_كومبات_بانداس_كومبات_فروم_بانداس` | `scipp.compat.pandas_compat.from_pandas` | دالة |
| `سيب_كومبات_بانداس_كومبات_فروم_بانداس_داتافرام` | `scipp.compat.pandas_compat.from_pandas_dataframe` | دالة |
| `سيب_كومبات_بانداس_كومبات_فروم_بانداس_سيريس` | `scipp.compat.pandas_compat.from_pandas_series` | دالة |
| `سيب_كومبات_قاموس_إلى_قاموس` | `scipp.compat.dict.to_dict` | دالة |
| `سيب_كومبات_قاموس_فروم_قاموس` | `scipp.compat.dict.from_dict` | دالة |
| `سيب_كومبات_كساري_كومبات_إلى_كساري` | `scipp.compat.xarray_compat.to_xarray` | دالة |
| `سيب_كومبات_كساري_كومبات_فروم_كساري` | `scipp.compat.xarray_compat.from_xarray` | دالة |
| `سيب_كومبات_ورابينج_وراب_1_د` | `scipp.compat.wrapping.wrap1d` | دالة |
| `سيب_كونستانتس_فيسيكال_كونستانتس` | `scipp.constants.physical_constants` | دالة |
| `سيب_ونيتس_ونيت_الياسيس` | `scipp.units.UnitAliases` | دالة |
| `سيب_ونيتس_ونيت_الياسيس_امسح` | `scipp.units.UnitAliases.clear` | دالة |
| `سيب_ونيتس_ونيت_الياسيس_سكوبيد` | `scipp.units.UnitAliases.scoped` | دالة |
| `سيب_ونيتس_ونيت_الياسيس_عناصر` | `scipp.units.UnitAliases.items` | دالة |
| `سيب_ونيتس_ونيت_الياسيس_قيم` | `scipp.units.UnitAliases.values` | دالة |
| `سيب_ونيتس_ونيت_الياسيس_مفاتيح` | `scipp.units.UnitAliases.keys` | دالة |
| `سيب_يو_كسف_حمّل_كسف` | `scipp.io.csv.load_csv` | دالة |
| `سيب_يو_هدف_5_حمّل_هدف_5` | `scipp.io.hdf5.load_hdf5` | دالة |
| `سيب_يو_هدف_5_ساف_هدف_5` | `scipp.io.hdf5.save_hdf5` | دالة |
| `سيب_كوردس_جراف_TYPE_تشيكينج` | `scipp.coords.graph.TYPE_CHECKING` | ثابت |
| `سيب_كوردس_رول_TYPE_تشيكينج` | `scipp.coords.rule.TYPE_CHECKING` | ثابت |
| `سيب_كومبات_بانداس_كومبات_TYPE_تشيكينج` | `scipp.compat.pandas_compat.TYPE_CHECKING` | ثابت |
| `سيب_كومبات_كساري_كومبات_TYPE_تشيكينج` | `scipp.compat.xarray_compat.TYPE_CHECKING` | ثابت |
| `سيب_يو_هدف_5_TYPE_تشيكينج` | `scipp.io.hdf5.TYPE_CHECKING` | ثابت |
