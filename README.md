# مكتبة audiotsm للغة APL

مكتبة audiotsm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `audiotsm`.

## التثبيت

```
عمار مكتبة تحميل audiotsm
```

أو من داخل مشروعك:

```apl
استورد audiotsm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `audiotsm`، فلازم تكون متسطبة:

```
pip install audiotsm
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 57، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM` | `audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_اقرأ_فروم` | `audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.read_from` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_اكتب_إلى` | `audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.write_to` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_امسح` | `audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.clear` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_جلب_أقصى_اوتبوت_طول` | `audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.get_max_output_length` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_ضبط_سبيد` | `audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.set_speed` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_فلوش_إلى` | `audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.flush_to` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_كونفيرتير` | `audiotsm.base.analysis_synthesis.Converter` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_كونفيرتير_امسح` | `audiotsm.base.analysis_synthesis.Converter.clear` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_كونفيرتير_ضبط_اناليسيس_هوب` | `audiotsm.base.analysis_synthesis.Converter.set_analysis_hop` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_كونفيرتير_كونفيرت_فرام` | `audiotsm.base.analysis_synthesis.Converter.convert_frame` | دالة |
| `اوديوتسم_أساس_تسم_TSM` | `audiotsm.base.tsm.TSM` | دالة |
| `اوديوتسم_أساس_تسم_TSM_اقرأ_فروم` | `audiotsm.base.tsm.TSM.read_from` | دالة |
| `اوديوتسم_أساس_تسم_TSM_اكتب_إلى` | `audiotsm.base.tsm.TSM.write_to` | دالة |
| `اوديوتسم_أساس_تسم_TSM_امسح` | `audiotsm.base.tsm.TSM.clear` | دالة |
| `اوديوتسم_أساس_تسم_TSM_جلب_أقصى_اوتبوت_طول` | `audiotsm.base.tsm.TSM.get_max_output_length` | دالة |
| `اوديوتسم_أساس_تسم_TSM_شغّل` | `audiotsm.base.tsm.TSM.run` | دالة |
| `اوديوتسم_أساس_تسم_TSM_ضبط_سبيد` | `audiotsm.base.tsm.TSM.set_speed` | دالة |
| `اوديوتسم_أساس_تسم_TSM_فلوش_إلى` | `audiotsm.base.tsm.TSM.flush_to` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير` | `audiotsm.utils.cbuffer.CBuffer` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_أضف` | `audiotsm.utils.cbuffer.CBuffer.add` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_إلى_اري` | `audiotsm.utils.cbuffer.CBuffer.to_array` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_احذف` | `audiotsm.utils.cbuffer.CBuffer.remove` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_اطّلع` | `audiotsm.utils.cbuffer.CBuffer.peek` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_اقرأ` | `audiotsm.utils.cbuffer.CBuffer.read` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_اقرأ_فروم` | `audiotsm.utils.cbuffer.CBuffer.read_from` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_اكتب` | `audiotsm.utils.cbuffer.CBuffer.write` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_اكتب_إلى` | `audiotsm.utils.cbuffer.CBuffer.write_to` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_ديفيد` | `audiotsm.utils.cbuffer.CBuffer.divide` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_ضبط_ريدي` | `audiotsm.utils.cbuffer.CBuffer.set_ready` | دالة |
| `اوديوتسم_وتيلس_كبوفير_C_بوفير_يمين_حشو` | `audiotsm.utils.cbuffer.CBuffer.right_pad` | دالة |
| `اوديوتسم_وتيلس_نوافذ_ابلي` | `audiotsm.utils.windows.apply` | دالة |
| `اوديوتسم_وتيلس_نوافذ_ضرب` | `audiotsm.utils.windows.product` | دالة |
| `اوديوتسم_وتيلس_نوافذ_هانينج` | `audiotsm.utils.windows.hanning` | دالة |
| `اوديوتسم_وتيلس_نورماليزيبوفير_نورماليز_بوفير` | `audiotsm.utils.normalizebuffer.NormalizeBuffer` | دالة |
| `اوديوتسم_وتيلس_نورماليزيبوفير_نورماليز_بوفير_أضف` | `audiotsm.utils.normalizebuffer.NormalizeBuffer.add` | دالة |
| `اوديوتسم_وتيلس_نورماليزيبوفير_نورماليز_بوفير_إلى_اري` | `audiotsm.utils.normalizebuffer.NormalizeBuffer.to_array` | دالة |
| `اوديوتسم_وتيلس_نورماليزيبوفير_نورماليز_بوفير_احذف` | `audiotsm.utils.normalizebuffer.NormalizeBuffer.remove` | دالة |
| `اوديوتسم_يو_أساس_ريدير` | `audiotsm.io.base.Reader` | دالة |
| `اوديوتسم_يو_أساس_ريدير_اقرأ` | `audiotsm.io.base.Reader.read` | دالة |
| `اوديوتسم_يو_أساس_ريدير_سكيب` | `audiotsm.io.base.Reader.skip` | دالة |
| `اوديوتسم_يو_أساس_وريتير` | `audiotsm.io.base.Writer` | دالة |
| `اوديوتسم_يو_أساس_وريتير_اكتب` | `audiotsm.io.base.Writer.write` | دالة |
| `اوديوتسم_يو_اري_اري_ريدير` | `audiotsm.io.array.ArrayReader` | دالة |
| `اوديوتسم_يو_اري_اري_ريدير_اقرأ` | `audiotsm.io.array.ArrayReader.read` | دالة |
| `اوديوتسم_يو_اري_اري_ريدير_سكيب` | `audiotsm.io.array.ArrayReader.skip` | دالة |
| `اوديوتسم_يو_اري_اري_وريتير` | `audiotsm.io.array.ArrayWriter` | دالة |
| `اوديوتسم_يو_اري_اري_وريتير_اكتب` | `audiotsm.io.array.ArrayWriter.write` | دالة |
| `اوديوتسم_يو_اري_ثابت_اري_وريتير` | `audiotsm.io.array.FixedArrayWriter` | دالة |
| `اوديوتسم_يو_اري_ثابت_اري_وريتير_اكتب` | `audiotsm.io.array.FixedArrayWriter.write` | دالة |
| `اوديوتسم_يو_واف_واف_ريدير` | `audiotsm.io.wav.WavReader` | دالة |
| `اوديوتسم_يو_واف_واف_ريدير_أغلق` | `audiotsm.io.wav.WavReader.close` | دالة |
| `اوديوتسم_يو_واف_واف_ريدير_اقرأ` | `audiotsm.io.wav.WavReader.read` | دالة |
| `اوديوتسم_يو_واف_واف_ريدير_سكيب` | `audiotsm.io.wav.WavReader.skip` | دالة |
| `اوديوتسم_يو_واف_واف_وريتير` | `audiotsm.io.wav.WavWriter` | دالة |
| `اوديوتسم_يو_واف_واف_وريتير_أغلق` | `audiotsm.io.wav.WavWriter.close` | دالة |
| `اوديوتسم_يو_واف_واف_وريتير_اكتب` | `audiotsm.io.wav.WavWriter.write` | دالة |
| `اوديوتسم_أساس_اناليسيس_سينثيسيس_يبسيلون` | `audiotsm.base.analysis_synthesis.EPSILON` | ثابت |
