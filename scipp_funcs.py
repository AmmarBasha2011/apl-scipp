"""مولّد تلقائياً — مكتبة scipp لـ APL.

مكتبة scipp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scipp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCIPP_FUNCS = {
    "سيب_بيانات_بيانات_كسي": "scipp.data.data_xy",
    "سيب_بيانات_بينيد_كس": "scipp.data.binned_x",
    "سيب_بيانات_بينيد_كسي": "scipp.data.binned_xy",
    "سيب_بيانات_تابل_كسيز": "scipp.data.table_xyz",
    "سيب_بيانات_جلب_مسار": "scipp.data.get_path",
    "سيب_بيانات_رهيسي_فلاريس": "scipp.data.rhessi_flares",
    "سيب_بيانات_فولكان_ستيل_سترين_بيانات": "scipp.data.vulcan_steel_strain_data",
    "سيب_بينينج_ماك_بينيد": "scipp.binning.make_binned",
    "سيب_بينينج_ماك_هيستوجراميد": "scipp.binning.make_histogrammed",
    "سيب_تسجيل_امسح_سجل_ويدجيت": "scipp.logging.clear_log_widget",
    "سيب_تسجيل_جلب_سجل_ويدجيت": "scipp.logging.get_log_widget",
    "سيب_تسجيل_جلب_لوجير": "scipp.logging.get_logger",
    "سيب_تسجيل_جلب_ويدجيت_هاندلير": "scipp.logging.get_widget_handler",
    "سيب_تسجيل_ديسبلي_لوجس": "scipp.logging.display_logs",
    "سيب_تسجيل_ماك_سجل_ويدجيت": "scipp.logging.make_log_widget",
    "سيب_تسجيل_ماك_ويدجيت_هاندلير": "scipp.logging.make_widget_handler",
    "سيب_تسجيل_ويدجيت_سجل_ريكورد": "scipp.logging.WidgetLogRecord",
    "سيب_تسجيل_ويدجيت_هاندلير": "scipp.logging.WidgetHandler",
    "سيب_تسجيل_ويدجيت_هاندلير_يميت": "scipp.logging.WidgetHandler.emit",
    "سيب_تيبينج_هل_سكالار": "scipp.typing.is_scalar",
    "سيب_تيبينج_يملك_تاريخ_ووقت_نوع": "scipp.typing.has_datetime_type",
    "سيب_تيبينج_يملك_فيكتور_نوع": "scipp.typing.has_vector_type",
    "سيب_تيبينج_يملك_نص_نوع": "scipp.typing.has_string_type",
    "سيب_تيبينج_يملك_نوميريك_نوع": "scipp.typing.has_numeric_type",
    "سيب_سباتيال_اس_فيكتورس": "scipp.spatial.as_vectors",
    "سيب_سباتيال_افين_ترانسفورم": "scipp.spatial.affine_transform",
    "سيب_سباتيال_افين_ترانسفورمس": "scipp.spatial.affine_transforms",
    "سيب_سباتيال_ترانسلاتيونس": "scipp.spatial.translations",
    "سيب_سباتيال_ترجمة": "scipp.spatial.translation",
    "سيب_سباتيال_روتاتيون": "scipp.spatial.rotation",
    "سيب_سباتيال_روتاتيون_اس_روتفيك": "scipp.spatial.rotation_as_rotvec",
    "سيب_سباتيال_روتاتيونس": "scipp.spatial.rotations",
    "سيب_سباتيال_روتاتيونس_فروم_روتفيكس": "scipp.spatial.rotations_from_rotvecs",
    "سيب_سباتيال_سكالينج_فروم_فيكتور": "scipp.spatial.scaling_from_vector",
    "سيب_سباتيال_سكالينجس_فروم_فيكتورس": "scipp.spatial.scalings_from_vectors",
    "سيب_سباتيال_لينير_ترانسفورم": "scipp.spatial.linear_transform",
    "سيب_سباتيال_لينير_ترانسفورمس": "scipp.spatial.linear_transforms",
    "سيب_سباتيال_ينف": "scipp.spatial.inv",
    "سيب_سفينكسيكست_اوتوبلوت_أضف_بلوت_ديريكتيفيس": "scipp.sphinxext.autoplot.add_plot_directives",
    "سيب_سفينكسيكست_اوتوبلوت_اوتوبلوت_ديسابل": "scipp.sphinxext.autoplot.AutoplotDisable",
    "سيب_سفينكسيكست_اوتوبلوت_اوتوبلوت_ديسابل_شغّل": "scipp.sphinxext.autoplot.AutoplotDisable.run",
    "سيب_سفينكسيكست_اوتوبلوت_سيتوب": "scipp.sphinxext.autoplot.setup",
    "سيب_سيبي_سيجنال_SOS": "scipp.scipy.signal.SOS",
    "سيب_سيبي_سيجنال_SOS_فيلتفيلت": "scipp.scipy.signal.SOS.filtfilt",
    "سيب_سيبي_سيجنال_بوتير": "scipp.scipy.signal.butter",
    "سيب_سيبي_سيجنال_جد_بيكس": "scipp.scipy.signal.find_peaks",
    "سيب_سيبي_سيجنال_سوسفيلتفيلت": "scipp.scipy.signal.sosfiltfilt",
    "سيب_سيبي_نديماج_جاوسيان_صفّي": "scipp.scipy.ndimage.gaussian_filter",
    "سيب_سيبي_وبتيميز_كورف_فيت": "scipp.scipy.optimize.curve_fit",
    "سيب_سيبي_ينتيجرات_ترابيزويد": "scipp.scipy.integrate.trapezoid",
    "سيب_سيبي_ينتيجرات_سيمبسون": "scipp.scipy.integrate.simpson",
    "سيب_سيبي_ينتيربولات_ينتيرب_1_د": "scipp.scipy.interpolate.interp1d",
    "سيب_سيرياليزاتيون_ديسيرياليز": "scipp.serialization.deserialize",
    "سيب_سيرياليزاتيون_سيرياليز": "scipp.serialization.serialize",
    "سيب_فورمات_فورماتير_فورمات_فاريابل": "scipp.format.formatter.format_variable",
    "سيب_فيسيبل_ديبريكاتيون_وارنينج": "scipp.VisibleDeprecationWarning",
    "سيب_كوردس_جراف_جراف": "scipp.coords.graph.Graph",
    "سيب_كوردس_جراف_جراف_بارينتس_من": "scipp.coords.graph.Graph.parents_of",
    "سيب_كوردس_جراف_جراف_تشيلدرين_من": "scipp.coords.graph.Graph.children_of",
    "سيب_كوردس_جراف_جراف_جراف_فور": "scipp.coords.graph.Graph.graph_for",
    "سيب_كوردس_جراف_جراف_شو": "scipp.coords.graph.Graph.show",
    "سيب_كوردس_جراف_جراف_عناصر": "scipp.coords.graph.Graph.items",
    "سيب_كوردس_جراف_جراف_نوديس": "scipp.coords.graph.Graph.nodes",
    "سيب_كوردس_جراف_جراف_نوديس_توبولوجيكالي": "scipp.coords.graph.Graph.nodes_topologically",
    "سيب_كوردس_جراف_رول_تسلسل": "scipp.coords.graph.rule_sequence",
    "سيب_كوردس_خيارات_خيارات": "scipp.coords.options.Options",
    "سيب_كوردس_رول_رول": "scipp.coords.rule.Rule",
    "سيب_كوردس_رول_رول_اوتبوت_ناميس": "scipp.coords.rule.rule_output_names",
    "سيب_كوردس_رول_روليس_من_نوع": "scipp.coords.rule.rules_of_type",
    "سيب_كوردس_رول_رينام_رول": "scipp.coords.rule.RenameRule",
    "سيب_كوردس_رول_فيتش_رول": "scipp.coords.rule.FetchRule",
    "سيب_كوردس_رول_كومبوت_رول": "scipp.coords.rule.ComputeRule",
    "سيب_كوردس_كورد_تابل_كورد_تابل": "scipp.coords.coord_table.CoordTable",
    "سيب_كوردس_كورد_تابل_كورد_تابل_أضف": "scipp.coords.coord_table.CoordTable.add",
    "سيب_كوردس_كورد_تابل_كورد_تابل_إجمالي_وساجيس": "scipp.coords.coord_table.CoordTable.total_usages",
    "سيب_كوردس_كورد_تابل_كورد_تابل_استهلك": "scipp.coords.coord_table.CoordTable.consume",
    "سيب_كوردس_كورد_تابل_كورد_تابل_عناصر": "scipp.coords.coord_table.CoordTable.items",
    "سيب_كوردس_كورد_كورد": "scipp.coords.coord.Coord",
    "سيب_كوردس_كورد_كورد_وس": "scipp.coords.coord.Coord.use",
    "سيب_كوردس_كورد_كورد_يملك_ديم": "scipp.coords.coord.Coord.has_dim",
    "سيب_كومبات_بانداس_كومبات_بارس_براكيت_هيدير": "scipp.compat.pandas_compat.parse_bracket_header",
    "سيب_كومبات_بانداس_كومبات_فروم_بانداس": "scipp.compat.pandas_compat.from_pandas",
    "سيب_كومبات_بانداس_كومبات_فروم_بانداس_داتافرام": "scipp.compat.pandas_compat.from_pandas_dataframe",
    "سيب_كومبات_بانداس_كومبات_فروم_بانداس_سيريس": "scipp.compat.pandas_compat.from_pandas_series",
    "سيب_كومبات_قاموس_إلى_قاموس": "scipp.compat.dict.to_dict",
    "سيب_كومبات_قاموس_فروم_قاموس": "scipp.compat.dict.from_dict",
    "سيب_كومبات_كساري_كومبات_إلى_كساري": "scipp.compat.xarray_compat.to_xarray",
    "سيب_كومبات_كساري_كومبات_فروم_كساري": "scipp.compat.xarray_compat.from_xarray",
    "سيب_كومبات_ورابينج_وراب_1_د": "scipp.compat.wrapping.wrap1d",
    "سيب_كونستانتس_فيسيكال_كونستانتس": "scipp.constants.physical_constants",
    "سيب_ونيتس_ونيت_الياسيس": "scipp.units.UnitAliases",
    "سيب_ونيتس_ونيت_الياسيس_امسح": "scipp.units.UnitAliases.clear",
    "سيب_ونيتس_ونيت_الياسيس_سكوبيد": "scipp.units.UnitAliases.scoped",
    "سيب_ونيتس_ونيت_الياسيس_عناصر": "scipp.units.UnitAliases.items",
    "سيب_ونيتس_ونيت_الياسيس_قيم": "scipp.units.UnitAliases.values",
    "سيب_ونيتس_ونيت_الياسيس_مفاتيح": "scipp.units.UnitAliases.keys",
    "سيب_يو_كسف_حمّل_كسف": "scipp.io.csv.load_csv",
    "سيب_يو_هدف_5_حمّل_هدف_5": "scipp.io.hdf5.load_hdf5",
    "سيب_يو_هدف_5_ساف_هدف_5": "scipp.io.hdf5.save_hdf5",
}

SCIPP_CONSTS = {
    "سيب_كوردس_جراف_TYPE_تشيكينج": "scipp.coords.graph.TYPE_CHECKING",
    "سيب_كوردس_رول_TYPE_تشيكينج": "scipp.coords.rule.TYPE_CHECKING",
    "سيب_كومبات_بانداس_كومبات_TYPE_تشيكينج": "scipp.compat.pandas_compat.TYPE_CHECKING",
    "سيب_كومبات_كساري_كومبات_TYPE_تشيكينج": "scipp.compat.xarray_compat.TYPE_CHECKING",
    "سيب_يو_هدف_5_TYPE_تشيكينج": "scipp.io.hdf5.TYPE_CHECKING",
}

IMPORT_MODULES = ['scipp', 'scipp.binning', 'scipp.compat.dict', 'scipp.compat.pandas_compat', 'scipp.compat.wrapping', 'scipp.compat.xarray_compat', 'scipp.constants', 'scipp.coords.coord', 'scipp.coords.coord_table', 'scipp.coords.graph', 'scipp.coords.options', 'scipp.coords.rule', 'scipp.coords.transform_coords', 'scipp.core.argument_handlers', 'scipp.core.arithmetic', 'scipp.core.assignments', 'scipp.core.bin_remapping', 'scipp.core.binning', 'scipp.core.bins', 'scipp.core.comparison', 'scipp.core.concepts', 'scipp.core.counts', 'scipp.core.cumulative', 'scipp.core.data_group', 'scipp.core.dataset', 'scipp.core.domains', 'scipp.core.groupby', 'scipp.core.hyperbolic', 'scipp.core.like', 'scipp.core.logical', 'scipp.core.math', 'scipp.core.operations', 'scipp.core.reduction', 'scipp.core.shape', 'scipp.core.structured', 'scipp.core.trigonometry', 'scipp.core.unary', 'scipp.core.util', 'scipp.core.variable', 'scipp.curve_fit', 'scipp.data', 'scipp.format.formatter', 'scipp.io.csv', 'scipp.io.hdf5', 'scipp.logging', 'scipp.operations', 'scipp.plotting', 'scipp.reduction', 'scipp.scipy.integrate', 'scipp.scipy.interpolate', 'scipp.scipy.ndimage', 'scipp.scipy.optimize', 'scipp.scipy.signal', 'scipp.serialization', 'scipp.spatial', 'scipp.sphinxext.autoplot', 'scipp.typing', 'scipp.units', 'scipp.utils.collapse_and_slices', 'scipp.utils.comparison', 'scipp.utils.graph', 'scipp.utils.pyshell', 'scipp.utils.to_string', 'scipp.visualization.colors', 'scipp.visualization.formatting_datagroup_html', 'scipp.visualization.formatting_html', 'scipp.visualization.html', 'scipp.visualization.resources', 'scipp.visualization.show', 'scipp.visualization.table']
IMPORT_CHECK = r"(?<![\w.])(?:scipp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCIPP_HELP = [
    "# scipp - مكتبة scipp للغة APL",
]

_SCIPP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scipp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCIPP_CONSTS:
        return SCIPP_CONSTS[word]
    if word in SCIPP_FUNCS:
        return SCIPP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCIPP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCIPP_TOKEN.sub(_scipp_replace, text)
