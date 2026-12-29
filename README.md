Last updated: 2026-12-04

# مكتبة pywhispercpp للغة APL

مكتبة pywhispercpp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pywhispercpp`.

## التثبيت

```
عمار مكتبة تحميل pywhispercpp
```

أو من داخل مشروعك:

```apl
استورد pywhispercpp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pywhispercpp`، فلازم تكون متسطبة:

```
pip install pywhispercpp
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 48، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوهيسبيركب_موديل_سيجمينت` | `pywhispercpp.model.Segment` | دالة |
| `بيوهيسبيركب_موديل_كونتيكست_بارامس` | `pywhispercpp.model.ContextParams` | دالة |
| `بيوهيسبيركب_موديل_موديل` | `pywhispercpp.model.Model` | دالة |
| `بيوهيسبيركب_موديل_موديل_افيلابل_لانجواجيس` | `pywhispercpp.model.Model.available_languages` | دالة |
| `بيوهيسبيركب_موديل_موديل_اوتو_ديتيكت_لانجواج` | `pywhispercpp.model.Model.auto_detect_language` | دالة |
| `بيوهيسبيركب_موديل_موديل_برينت_تيمينجس` | `pywhispercpp.model.Model.print_timings` | دالة |
| `بيوهيسبيركب_موديل_موديل_ترانسكريب` | `pywhispercpp.model.Model.transcribe` | دالة |
| `بيوهيسبيركب_موديل_موديل_جلب_بارامس` | `pywhispercpp.model.Model.get_params` | دالة |
| `بيوهيسبيركب_موديل_موديل_جلب_بارامس_ستشيما` | `pywhispercpp.model.Model.get_params_schema` | دالة |
| `بيوهيسبيركب_موديل_موديل_سيستيم_معلومات` | `pywhispercpp.model.Model.system_info` | دالة |
| `بيوهيسبيركب_موديل_موديل_لانج_أقصى_يد` | `pywhispercpp.model.Model.lang_max_id` | دالة |
| `بيوهيسبيركب_وتيلس_إلى_تيميستامب` | `pywhispercpp.utils.to_timestamp` | دالة |
| `بيوهيسبيركب_وتيلس_اوتبوت_تكست` | `pywhispercpp.utils.output_txt` | دالة |
| `بيوهيسبيركب_وتيلس_اوتبوت_سرت` | `pywhispercpp.utils.output_srt` | دالة |
| `بيوهيسبيركب_وتيلس_اوتبوت_فت` | `pywhispercpp.utils.output_vtt` | دالة |
| `بيوهيسبيركب_وتيلس_اوتبوت_كسف` | `pywhispercpp.utils.output_csv` | دالة |
| `بيوهيسبيركب_وتيلس_دونلود_موديل` | `pywhispercpp.utils.download_model` | دالة |
| `بيوهيسبيركب_وتيلس_ريديريكت_ستدير` | `pywhispercpp.utils.redirect_stderr` | دالة |
| `بيوهيسبيركب_وتيلس_ريسولف_موديل_مسار` | `pywhispercpp.utils.resolve_model_path` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_بي_وهيسبير_كب_وركير` | `pywhispercpp.examples.gui.PyWhisperCppWorker` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_بي_وهيسبير_كب_وركير_إيقاف` | `pywhispercpp.examples.gui.PyWhisperCppWorker.stop` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_بي_وهيسبير_كب_وركير_شغّل` | `pywhispercpp.examples.gui.PyWhisperCppWorker.run` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب` | `pywhispercpp.examples.gui.TranscriptionApp` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_إيقاف_ترانسكريبتيون` | `pywhispercpp.examples.gui.TranscriptionApp.stop_transcription` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_انسخ_كل_نص_إلى_كليبورد` | `pywhispercpp.examples.gui.TranscriptionApp.copy_all_text_to_clipboard` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_بدء_ترانسكريبتيون` | `pywhispercpp.examples.gui.TranscriptionApp.start_transcription` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_توجل_سيتينجس_فيسيبيليتي` | `pywhispercpp.examples.gui.TranscriptionApp.toggle_settings_visibility` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_حدّث_بروجريس` | `pywhispercpp.examples.gui.TranscriptionApp.update_progress` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_حدّث_ستاتوس` | `pywhispercpp.examples.gui.TranscriptionApp.update_status` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_سيليكت_ملف` | `pywhispercpp.examples.gui.TranscriptionApp.select_file` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_شو_اباوت_ديالوج` | `pywhispercpp.examples.gui.TranscriptionApp.show_about_dialog` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_عند_ترانسكريبتيون_خطأ` | `pywhispercpp.examples.gui.TranscriptionApp.on_transcription_error` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_عند_ترانسكريبتيون_فينيشيد` | `pywhispercpp.examples.gui.TranscriptionApp.on_transcription_finished` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_عند_ترانسكريبتيون_نتيجة` | `pywhispercpp.examples.gui.TranscriptionApp.on_transcription_result` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_عند_جديد_سيجمينت` | `pywhispercpp.examples.gui.TranscriptionApp.on_new_segment` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_فورمات_وقت` | `pywhispercpp.examples.gui.TranscriptionApp.format_time` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_يكسبورت_ترانسكريبتيون` | `pywhispercpp.examples.gui.TranscriptionApp.export_transcription` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_ترانسكريبتيون_اب_ينيت_UI` | `pywhispercpp.examples.gui.TranscriptionApp.initUI` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_جلب_موديل_رتّب_مفتاح` | `pywhispercpp.examples.gui.get_model_sort_key` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس` | `pywhispercpp.examples.gui.WorkerSignals` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_بروجريس` | `pywhispercpp.examples.gui.WorkerSignals.progress` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_خطأ` | `pywhispercpp.examples.gui.WorkerSignals.error` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_ستاتوس_حدّث` | `pywhispercpp.examples.gui.WorkerSignals.status_update` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_سيجمينت` | `pywhispercpp.examples.gui.WorkerSignals.segment` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_فينيشيد` | `pywhispercpp.examples.gui.WorkerSignals.finished` | دالة |
| `بيوهيسبيركب_يكسامبليس_جوي_وركير_سيجنالس_نتيجة` | `pywhispercpp.examples.gui.WorkerSignals.result` | دالة |
| `بيوهيسبيركب_يكسامبليس_مين_شغّل` | `pywhispercpp.examples.main.run` | دالة |
| `بيوهيسبيركب_يكسامبليس_مين_مين` | `pywhispercpp.examples.main.main` | دالة |
| `بيوهيسبيركب_كونستانتس_باكاج_NAME` | `pywhispercpp.constants.PACKAGE_NAME` | ثابت |
| `بيوهيسبيركب_كونستانتس_موديلس_BASE_URL` | `pywhispercpp.constants.MODELS_BASE_URL` | ثابت |
| `بيوهيسبيركب_كونستانتس_موديلس_بريفيكس_URL` | `pywhispercpp.constants.MODELS_PREFIX_URL` | ثابت |
| `بيوهيسبيركب_كونستانتس_وهيسبير_عينة_RATE` | `pywhispercpp.constants.WHISPER_SAMPLE_RATE` | ثابت |
| `بيوهيسبيركب_وتيلس_موديلس_BASE_URL` | `pywhispercpp.utils.MODELS_BASE_URL` | ثابت |
| `بيوهيسبيركب_وتيلس_موديلس_بريفيكس_URL` | `pywhispercpp.utils.MODELS_PREFIX_URL` | ثابت |
| `بيوهيسبيركب_يكسامبليس_جوي_ستيليشيت` | `pywhispercpp.examples.gui.STYLESHEET` | ثابت |
