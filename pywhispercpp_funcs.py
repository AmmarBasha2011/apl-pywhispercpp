"""مولّد تلقائياً — مكتبة pywhispercpp لـ APL.

مكتبة pywhispercpp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pywhispercpp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYWHISPERCPP_FUNCS = {
    "بيوهيسبيركب_موديل_سيجمينت": "pywhispercpp.model.Segment",
    "بيوهيسبيركب_موديل_كونتيكست_بارامس": "pywhispercpp.model.ContextParams",
    "بيوهيسبيركب_موديل_موديل": "pywhispercpp.model.Model",
    "بيوهيسبيركب_موديل_موديل_افيلابل_لانجواجيس": "pywhispercpp.model.Model.available_languages",
    "بيوهيسبيركب_موديل_موديل_اوتو_ديتيكت_لانجواج": "pywhispercpp.model.Model.auto_detect_language",
    "بيوهيسبيركب_موديل_موديل_برينت_تيمينجس": "pywhispercpp.model.Model.print_timings",
    "بيوهيسبيركب_موديل_موديل_ترانسكريب": "pywhispercpp.model.Model.transcribe",
    "بيوهيسبيركب_موديل_موديل_جلب_بارامس": "pywhispercpp.model.Model.get_params",
    "بيوهيسبيركب_موديل_موديل_جلب_بارامس_ستشيما": "pywhispercpp.model.Model.get_params_schema",
    "بيوهيسبيركب_موديل_موديل_سيستيم_معلومات": "pywhispercpp.model.Model.system_info",
    "بيوهيسبيركب_موديل_موديل_لانج_أقصى_يد": "pywhispercpp.model.Model.lang_max_id",
    "بيوهيسبيركب_وتيلس_إلى_تيميستامب": "pywhispercpp.utils.to_timestamp",
    "بيوهيسبيركب_وتيلس_اوتبوت_تكست": "pywhispercpp.utils.output_txt",
    "بيوهيسبيركب_وتيلس_اوتبوت_سرت": "pywhispercpp.utils.output_srt",
    "بيوهيسبيركب_وتيلس_اوتبوت_فت": "pywhispercpp.utils.output_vtt",
    "بيوهيسبيركب_وتيلس_اوتبوت_كسف": "pywhispercpp.utils.output_csv",
    "بيوهيسبيركب_وتيلس_دونلود_موديل": "pywhispercpp.utils.download_model",
    "بيوهيسبيركب_وتيلس_ريديريكت_ستدير": "pywhispercpp.utils.redirect_stderr",
    "بيوهيسبيركب_وتيلس_ريسولف_موديل_مسار": "pywhispercpp.utils.resolve_model_path",
    "بيوهيسبيركب_يكسامبليس_جوي_بي_وهيسبير_كب_وركير": "pywhispercpp.examples.gui.PyWhisperCppWorker",
    "بيوهيسبيركب_يكسامبليس_جوي_بي_وهيسبير_كب_وركير_إيقاف": "pywhispercpp.examples.gui.PyWhisperCppWorker.stop",
    "بيوهيسبيركب_يكسامبليس_جوي_بي_وهيسبير_كب_وركير_شغّل": "pywhispercpp.examples.gui.PyWhisperCppWorker.run",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب": "pywhispercpp.examples.gui.TranscriptionApp",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_إيقاف_ترانسكريبتيون": "pywhispercpp.examples.gui.TranscriptionApp.stop_transcription",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_انسخ_كل_نص_إلى_كليبورد": "pywhispercpp.examples.gui.TranscriptionApp.copy_all_text_to_clipboard",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_بدء_ترانسكريبتيون": "pywhispercpp.examples.gui.TranscriptionApp.start_transcription",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_توجل_سيتينجس_فيسيبيليتي": "pywhispercpp.examples.gui.TranscriptionApp.toggle_settings_visibility",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_حدّث_بروجريس": "pywhispercpp.examples.gui.TranscriptionApp.update_progress",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_حدّث_ستاتوس": "pywhispercpp.examples.gui.TranscriptionApp.update_status",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_سيليكت_ملف": "pywhispercpp.examples.gui.TranscriptionApp.select_file",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_شو_اباوت_ديالوج": "pywhispercpp.examples.gui.TranscriptionApp.show_about_dialog",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_عند_ترانسكريبتيون_خطأ": "pywhispercpp.examples.gui.TranscriptionApp.on_transcription_error",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_عند_ترانسكريبتيون_فينيشيد": "pywhispercpp.examples.gui.TranscriptionApp.on_transcription_finished",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_عند_ترانسكريبتيون_نتيجة": "pywhispercpp.examples.gui.TranscriptionApp.on_transcription_result",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_عند_جديد_سيجمينت": "pywhispercpp.examples.gui.TranscriptionApp.on_new_segment",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_فورمات_وقت": "pywhispercpp.examples.gui.TranscriptionApp.format_time",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_يكسبورت_ترانسكريبتيون": "pywhispercpp.examples.gui.TranscriptionApp.export_transcription",
    "بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_ينيت_UI": "pywhispercpp.examples.gui.TranscriptionApp.initUI",
    "بيوهيسبيركب_يكسامبليس_جوي_جلب_موديل_رتّب_مفتاح": "pywhispercpp.examples.gui.get_model_sort_key",
    "بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس": "pywhispercpp.examples.gui.WorkerSignals",
    "بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_بروجريس": "pywhispercpp.examples.gui.WorkerSignals.progress",
    "بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_خطأ": "pywhispercpp.examples.gui.WorkerSignals.error",
    "بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_ستاتوس_حدّث": "pywhispercpp.examples.gui.WorkerSignals.status_update",
    "بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_سيجمينت": "pywhispercpp.examples.gui.WorkerSignals.segment",
    "بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_فينيشيد": "pywhispercpp.examples.gui.WorkerSignals.finished",
    "بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_نتيجة": "pywhispercpp.examples.gui.WorkerSignals.result",
    "بيوهيسبيركب_يكسامبليس_مين_شغّل": "pywhispercpp.examples.main.run",
    "بيوهيسبيركب_يكسامبليس_مين_مين": "pywhispercpp.examples.main.main",
}

PYWHISPERCPP_CONSTS = {
    "بيوهيسبيركب_كونستانتس_باكاج_NAME": "pywhispercpp.constants.PACKAGE_NAME",
    "بيوهيسبيركب_كونستانتس_موديلس_BASE_URL": "pywhispercpp.constants.MODELS_BASE_URL",
    "بيوهيسبيركب_كونستانتس_موديلس_بريفيكس_URL": "pywhispercpp.constants.MODELS_PREFIX_URL",
    "بيوهيسبيركب_كونستانتس_وهيسبير_عينة_RATE": "pywhispercpp.constants.WHISPER_SAMPLE_RATE",
    "بيوهيسبيركب_وتيلس_موديلس_BASE_URL": "pywhispercpp.utils.MODELS_BASE_URL",
    "بيوهيسبيركب_وتيلس_موديلس_بريفيكس_URL": "pywhispercpp.utils.MODELS_PREFIX_URL",
    "بيوهيسبيركب_يكسامبليس_جوي_ستيليشيت": "pywhispercpp.examples.gui.STYLESHEET",
}

IMPORT_MODULES = ['pywhispercpp', 'pywhispercpp.constants', 'pywhispercpp.examples.gui', 'pywhispercpp.examples.main', 'pywhispercpp.model', 'pywhispercpp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pywhispercpp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYWHISPERCPP_HELP = [
    "# pywhispercpp - مكتبة pywhispercpp للغة APL",
]

_PYWHISPERCPP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pywhispercpp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYWHISPERCPP_CONSTS:
        return PYWHISPERCPP_CONSTS[word]
    if word in PYWHISPERCPP_FUNCS:
        return PYWHISPERCPP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYWHISPERCPP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYWHISPERCPP_TOKEN.sub(_pywhispercpp_replace, text)
