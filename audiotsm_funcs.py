"""مولّد تلقائياً — مكتبة audiotsm لـ APL.

مكتبة audiotsm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية audiotsm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUDIOTSM_FUNCS = {
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM": "audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_اقرأ_فروم": "audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.read_from",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_اكتب_إلى": "audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.write_to",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_امسح": "audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.clear",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_جلب_أقصى_اوتبوت_طول": "audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.get_max_output_length",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_ضبط_سبيد": "audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.set_speed",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_اناليسيس_سينثيسيس_TSM_فلوش_إلى": "audiotsm.base.analysis_synthesis.AnalysisSynthesisTSM.flush_to",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_كونفيرتير": "audiotsm.base.analysis_synthesis.Converter",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_كونفيرتير_امسح": "audiotsm.base.analysis_synthesis.Converter.clear",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_كونفيرتير_ضبط_اناليسيس_هوب": "audiotsm.base.analysis_synthesis.Converter.set_analysis_hop",
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_كونفيرتير_كونفيرت_فرام": "audiotsm.base.analysis_synthesis.Converter.convert_frame",
    "اوديوتسم_أساس_تسم_TSM": "audiotsm.base.tsm.TSM",
    "اوديوتسم_أساس_تسم_TSM_اقرأ_فروم": "audiotsm.base.tsm.TSM.read_from",
    "اوديوتسم_أساس_تسم_TSM_اكتب_إلى": "audiotsm.base.tsm.TSM.write_to",
    "اوديوتسم_أساس_تسم_TSM_امسح": "audiotsm.base.tsm.TSM.clear",
    "اوديوتسم_أساس_تسم_TSM_جلب_أقصى_اوتبوت_طول": "audiotsm.base.tsm.TSM.get_max_output_length",
    "اوديوتسم_أساس_تسم_TSM_شغّل": "audiotsm.base.tsm.TSM.run",
    "اوديوتسم_أساس_تسم_TSM_ضبط_سبيد": "audiotsm.base.tsm.TSM.set_speed",
    "اوديوتسم_أساس_تسم_TSM_فلوش_إلى": "audiotsm.base.tsm.TSM.flush_to",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير": "audiotsm.utils.cbuffer.CBuffer",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_أضف": "audiotsm.utils.cbuffer.CBuffer.add",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_إلى_اري": "audiotsm.utils.cbuffer.CBuffer.to_array",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_احذف": "audiotsm.utils.cbuffer.CBuffer.remove",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_اطّلع": "audiotsm.utils.cbuffer.CBuffer.peek",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_اقرأ": "audiotsm.utils.cbuffer.CBuffer.read",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_اقرأ_فروم": "audiotsm.utils.cbuffer.CBuffer.read_from",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_اكتب": "audiotsm.utils.cbuffer.CBuffer.write",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_اكتب_إلى": "audiotsm.utils.cbuffer.CBuffer.write_to",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_ديفيد": "audiotsm.utils.cbuffer.CBuffer.divide",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_ضبط_ريدي": "audiotsm.utils.cbuffer.CBuffer.set_ready",
    "اوديوتسم_وتيلس_كبوفير_C_بوفير_يمين_حشو": "audiotsm.utils.cbuffer.CBuffer.right_pad",
    "اوديوتسم_وتيلس_نوافذ_ابلي": "audiotsm.utils.windows.apply",
    "اوديوتسم_وتيلس_نوافذ_ضرب": "audiotsm.utils.windows.product",
    "اوديوتسم_وتيلس_نوافذ_هانينج": "audiotsm.utils.windows.hanning",
    "اوديوتسم_وتيلس_نورماليزيبوفير_نورماليز_بوفير": "audiotsm.utils.normalizebuffer.NormalizeBuffer",
    "اوديوتسم_وتيلس_نورماليزيبوفير_نورماليز_بوفير_أضف": "audiotsm.utils.normalizebuffer.NormalizeBuffer.add",
    "اوديوتسم_وتيلس_نورماليزيبوفير_نورماليز_بوفير_إلى_اري": "audiotsm.utils.normalizebuffer.NormalizeBuffer.to_array",
    "اوديوتسم_وتيلس_نورماليزيبوفير_نورماليز_بوفير_احذف": "audiotsm.utils.normalizebuffer.NormalizeBuffer.remove",
    "اوديوتسم_يو_أساس_ريدير": "audiotsm.io.base.Reader",
    "اوديوتسم_يو_أساس_ريدير_اقرأ": "audiotsm.io.base.Reader.read",
    "اوديوتسم_يو_أساس_ريدير_سكيب": "audiotsm.io.base.Reader.skip",
    "اوديوتسم_يو_أساس_وريتير": "audiotsm.io.base.Writer",
    "اوديوتسم_يو_أساس_وريتير_اكتب": "audiotsm.io.base.Writer.write",
    "اوديوتسم_يو_اري_اري_ريدير": "audiotsm.io.array.ArrayReader",
    "اوديوتسم_يو_اري_اري_ريدير_اقرأ": "audiotsm.io.array.ArrayReader.read",
    "اوديوتسم_يو_اري_اري_ريدير_سكيب": "audiotsm.io.array.ArrayReader.skip",
    "اوديوتسم_يو_اري_اري_وريتير": "audiotsm.io.array.ArrayWriter",
    "اوديوتسم_يو_اري_اري_وريتير_اكتب": "audiotsm.io.array.ArrayWriter.write",
    "اوديوتسم_يو_اري_ثابت_اري_وريتير": "audiotsm.io.array.FixedArrayWriter",
    "اوديوتسم_يو_اري_ثابت_اري_وريتير_اكتب": "audiotsm.io.array.FixedArrayWriter.write",
    "اوديوتسم_يو_واف_واف_ريدير": "audiotsm.io.wav.WavReader",
    "اوديوتسم_يو_واف_واف_ريدير_أغلق": "audiotsm.io.wav.WavReader.close",
    "اوديوتسم_يو_واف_واف_ريدير_اقرأ": "audiotsm.io.wav.WavReader.read",
    "اوديوتسم_يو_واف_واف_ريدير_سكيب": "audiotsm.io.wav.WavReader.skip",
    "اوديوتسم_يو_واف_واف_وريتير": "audiotsm.io.wav.WavWriter",
    "اوديوتسم_يو_واف_واف_وريتير_أغلق": "audiotsm.io.wav.WavWriter.close",
    "اوديوتسم_يو_واف_واف_وريتير_اكتب": "audiotsm.io.wav.WavWriter.write",
}

AUDIOTSM_CONSTS = {
    "اوديوتسم_أساس_اناليسيس_سينثيسيس_يبسيلون": "audiotsm.base.analysis_synthesis.EPSILON",
}

IMPORT_MODULES = ['audiotsm', 'audiotsm.base.analysis_synthesis', 'audiotsm.base.tsm', 'audiotsm.io.array', 'audiotsm.io.base', 'audiotsm.io.wav', 'audiotsm.ola', 'audiotsm.phasevocoder', 'audiotsm.utils.cbuffer', 'audiotsm.utils.normalizebuffer', 'audiotsm.utils.windows', 'audiotsm.wsola']
IMPORT_CHECK = r"(?<![\w.])(?:audiotsm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUDIOTSM_HELP = [
    "# audiotsm - مكتبة audiotsm للغة APL",
]

_AUDIOTSM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _audiotsm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUDIOTSM_CONSTS:
        return AUDIOTSM_CONSTS[word]
    if word in AUDIOTSM_FUNCS:
        return AUDIOTSM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUDIOTSM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUDIOTSM_TOKEN.sub(_audiotsm_replace, text)
