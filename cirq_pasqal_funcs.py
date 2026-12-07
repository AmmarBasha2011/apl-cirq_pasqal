"""مولّد تلقائياً — مكتبة cirq_pasqal لـ APL.

مكتبة cirq_pasqal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cirq_pasqal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CIRQ_PASQAL_FUNCS = {
    "سيرق_باسقال_باسقال_جاتيسيت_باسقال_جاتيسيت": "cirq_pasqal.pasqal_gateset.PasqalGateset",
    "سيرق_باسقال_باسقال_جاتيسيت_باسقال_جاتيسيت_ديكومبوس_إلى_تارجيت_جاتيسيت": "cirq_pasqal.pasqal_gateset.PasqalGateset.decompose_to_target_gateset",
    "سيرق_باسقال_باسقال_جاتيسيت_قسّم_مولتي_وب_مومينتس": "cirq_pasqal.pasqal_gateset.split_multi_op_moments",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك": "cirq_pasqal.pasqal_device.PasqalDevice",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك_فاليدات_سيركويت": "cirq_pasqal.pasqal_device.PasqalDevice.validate_circuit",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك_فاليدات_وبيراتيون": "cirq_pasqal.pasqal_device.PasqalDevice.validate_operation",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك_كوبيت_قائمة": "cirq_pasqal.pasqal_device.PasqalDevice.qubit_list",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك_هل_باسقال_ديفيك_وب": "cirq_pasqal.pasqal_device.PasqalDevice.is_pasqal_device_op",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك": "cirq_pasqal.pasqal_device.PasqalVirtualDevice",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك_ديستانك": "cirq_pasqal.pasqal_device.PasqalVirtualDevice.distance",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك_فاليدات_مومينت": "cirq_pasqal.pasqal_device.PasqalVirtualDevice.validate_moment",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك_فاليدات_وبيراتيون": "cirq_pasqal.pasqal_device.PasqalVirtualDevice.validate_operation",
    "سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك_مينيمال_ديستانك": "cirq_pasqal.pasqal_device.PasqalVirtualDevice.minimal_distance",
    "سيرق_باسقال_باسقال_سامبلير_باسقال_سامبلير": "cirq_pasqal.pasqal_sampler.PasqalSampler",
    "سيرق_باسقال_باسقال_سامبلير_باسقال_سامبلير_شغّل_سويب": "cirq_pasqal.pasqal_sampler.PasqalSampler.run_sweep",
    "سيرق_باسقال_باسقال_سامبلير_باسقال_سامبلير_شغّل_سويب_اسينك": "cirq_pasqal.pasqal_sampler.PasqalSampler.run_sweep_async",
    "سيرق_باسقال_باسقال_كوبيتس_تو_D_كوبيت": "cirq_pasqal.pasqal_qubits.TwoDQubit",
    "سيرق_باسقال_باسقال_كوبيتس_تو_D_كوبيت_تريانجولار_لاتيك": "cirq_pasqal.pasqal_qubits.TwoDQubit.triangular_lattice",
    "سيرق_باسقال_باسقال_كوبيتس_تو_D_كوبيت_ريكت": "cirq_pasqal.pasqal_qubits.TwoDQubit.rect",
    "سيرق_باسقال_باسقال_كوبيتس_تو_D_كوبيت_سكوار": "cirq_pasqal.pasqal_qubits.TwoDQubit.square",
    "سيرق_باسقال_باسقال_كوبيتس_ثري_D_كوبيت": "cirq_pasqal.pasqal_qubits.ThreeDQubit",
    "سيرق_باسقال_باسقال_كوبيتس_ثري_D_كوبيت_باراليليب": "cirq_pasqal.pasqal_qubits.ThreeDQubit.parallelep",
    "سيرق_باسقال_باسقال_كوبيتس_ثري_D_كوبيت_ديستانك": "cirq_pasqal.pasqal_qubits.ThreeDQubit.distance",
    "سيرق_باسقال_باسقال_كوبيتس_ثري_D_كوبيت_كوب": "cirq_pasqal.pasqal_qubits.ThreeDQubit.cube",
    "سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل": "cirq_pasqal.pasqal_noise_model.PasqalNoiseModel",
    "سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_جلب_افتراضي_نويس_قاموس": "cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.get_default_noise_dict",
    "سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_جلب_وب_نص": "cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.get_op_string",
    "سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_نويسي_مومينت": "cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.noisy_moment",
    "سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_نويسي_مومينتس": "cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.noisy_moments",
    "سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_نويسي_وبيراتيون": "cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.noisy_operation",
}

CIRQ_PASQAL_CONSTS = {
    "سيرق_باسقال_باسقال_جاتيسيت_TYPE_تشيكينج": "cirq_pasqal.pasqal_gateset.TYPE_CHECKING",
    "سيرق_باسقال_جسون_ريسولفير_ذاكرة_مؤقتة_TYPE_تشيكينج": "cirq_pasqal.json_resolver_cache.TYPE_CHECKING",
}

IMPORT_MODULES = ['cirq_pasqal', 'cirq_pasqal.json_resolver_cache', 'cirq_pasqal.pasqal_device', 'cirq_pasqal.pasqal_gateset', 'cirq_pasqal.pasqal_noise_model', 'cirq_pasqal.pasqal_qubits', 'cirq_pasqal.pasqal_sampler']
IMPORT_CHECK = r"(?<![\w.])(?:cirq_pasqal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CIRQ_PASQAL_HELP = [
    "# cirq_pasqal - مكتبة cirq_pasqal للغة APL",
]

_CIRQ_PASQAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cirq_pasqal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CIRQ_PASQAL_CONSTS:
        return CIRQ_PASQAL_CONSTS[word]
    if word in CIRQ_PASQAL_FUNCS:
        return CIRQ_PASQAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CIRQ_PASQAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CIRQ_PASQAL_TOKEN.sub(_cirq_pasqal_replace, text)
