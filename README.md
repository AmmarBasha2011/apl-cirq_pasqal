# مكتبة cirq_pasqal للغة APL

مكتبة cirq_pasqal للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cirq_pasqal`.

## التثبيت

```
عمار مكتبة تحميل cirq_pasqal
```

أو من داخل مشروعك:

```apl
استورد cirq_pasqal
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cirq_pasqal`، فلازم تكون متسطبة:

```
pip install cirq-pasqal
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 30، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيرق_باسقال_باسقال_جاتيسيت_باسقال_جاتيسيت` | `cirq_pasqal.pasqal_gateset.PasqalGateset` | دالة |
| `سيرق_باسقال_باسقال_جاتيسيت_باسقال_جاتيسيت_ديكومبوس_إلى_تارجيت_جاتيسيت` | `cirq_pasqal.pasqal_gateset.PasqalGateset.decompose_to_target_gateset` | دالة |
| `سيرق_باسقال_باسقال_جاتيسيت_قسّم_مولتي_وب_مومينتس` | `cirq_pasqal.pasqal_gateset.split_multi_op_moments` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك` | `cirq_pasqal.pasqal_device.PasqalDevice` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك_فاليدات_سيركويت` | `cirq_pasqal.pasqal_device.PasqalDevice.validate_circuit` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك_فاليدات_وبيراتيون` | `cirq_pasqal.pasqal_device.PasqalDevice.validate_operation` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك_كوبيت_قائمة` | `cirq_pasqal.pasqal_device.PasqalDevice.qubit_list` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_ديفيك_هل_باسقال_ديفيك_وب` | `cirq_pasqal.pasqal_device.PasqalDevice.is_pasqal_device_op` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك` | `cirq_pasqal.pasqal_device.PasqalVirtualDevice` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك_ديستانك` | `cirq_pasqal.pasqal_device.PasqalVirtualDevice.distance` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك_فاليدات_مومينت` | `cirq_pasqal.pasqal_device.PasqalVirtualDevice.validate_moment` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك_فاليدات_وبيراتيون` | `cirq_pasqal.pasqal_device.PasqalVirtualDevice.validate_operation` | دالة |
| `سيرق_باسقال_باسقال_ديفيك_باسقال_فيرتوال_ديفيك_مينيمال_ديستانك` | `cirq_pasqal.pasqal_device.PasqalVirtualDevice.minimal_distance` | دالة |
| `سيرق_باسقال_باسقال_سامبلير_باسقال_سامبلير` | `cirq_pasqal.pasqal_sampler.PasqalSampler` | دالة |
| `سيرق_باسقال_باسقال_سامبلير_باسقال_سامبلير_شغّل_سويب` | `cirq_pasqal.pasqal_sampler.PasqalSampler.run_sweep` | دالة |
| `سيرق_باسقال_باسقال_سامبلير_باسقال_سامبلير_شغّل_سويب_اسينك` | `cirq_pasqal.pasqal_sampler.PasqalSampler.run_sweep_async` | دالة |
| `سيرق_باسقال_باسقال_كوبيتس_تو_D_كوبيت` | `cirq_pasqal.pasqal_qubits.TwoDQubit` | دالة |
| `سيرق_باسقال_باسقال_كوبيتس_تو_D_كوبيت_تريانجولار_لاتيك` | `cirq_pasqal.pasqal_qubits.TwoDQubit.triangular_lattice` | دالة |
| `سيرق_باسقال_باسقال_كوبيتس_تو_D_كوبيت_ريكت` | `cirq_pasqal.pasqal_qubits.TwoDQubit.rect` | دالة |
| `سيرق_باسقال_باسقال_كوبيتس_تو_D_كوبيت_سكوار` | `cirq_pasqal.pasqal_qubits.TwoDQubit.square` | دالة |
| `سيرق_باسقال_باسقال_كوبيتس_ثري_D_كوبيت` | `cirq_pasqal.pasqal_qubits.ThreeDQubit` | دالة |
| `سيرق_باسقال_باسقال_كوبيتس_ثري_D_كوبيت_باراليليب` | `cirq_pasqal.pasqal_qubits.ThreeDQubit.parallelep` | دالة |
| `سيرق_باسقال_باسقال_كوبيتس_ثري_D_كوبيت_ديستانك` | `cirq_pasqal.pasqal_qubits.ThreeDQubit.distance` | دالة |
| `سيرق_باسقال_باسقال_كوبيتس_ثري_D_كوبيت_كوب` | `cirq_pasqal.pasqal_qubits.ThreeDQubit.cube` | دالة |
| `سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل` | `cirq_pasqal.pasqal_noise_model.PasqalNoiseModel` | دالة |
| `سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_جلب_افتراضي_نويس_قاموس` | `cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.get_default_noise_dict` | دالة |
| `سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_جلب_وب_نص` | `cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.get_op_string` | دالة |
| `سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_نويسي_مومينت` | `cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.noisy_moment` | دالة |
| `سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_نويسي_مومينتس` | `cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.noisy_moments` | دالة |
| `سيرق_باسقال_باسقال_نويس_موديل_باسقال_نويس_موديل_نويسي_وبيراتيون` | `cirq_pasqal.pasqal_noise_model.PasqalNoiseModel.noisy_operation` | دالة |
| `سيرق_باسقال_باسقال_جاتيسيت_TYPE_تشيكينج` | `cirq_pasqal.pasqal_gateset.TYPE_CHECKING` | ثابت |
| `سيرق_باسقال_جسون_ريسولفير_ذاكرة_مؤقتة_TYPE_تشيكينج` | `cirq_pasqal.json_resolver_cache.TYPE_CHECKING` | ثابت |
