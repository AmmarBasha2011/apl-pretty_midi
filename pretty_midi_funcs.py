"""مولّد تلقائياً — مكتبة pretty_midi لـ APL.

مكتبة pretty_midi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pretty_midi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRETTY_MIDI_FUNCS = {
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI": "pretty_midi.pretty_midi.PrettyMIDI",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_احذف_ينفاليد_نوتيس": "pretty_midi.pretty_midi.PrettyMIDI.remove_invalid_notes",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_ادجوست_تيميس": "pretty_midi.pretty_midi.PrettyMIDI.adjust_times",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_اكتب": "pretty_midi.pretty_midi.PrettyMIDI.write",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_تيك_إلى_وقت": "pretty_midi.pretty_midi.PrettyMIDI.tick_to_time",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_بيانو_رول": "pretty_midi.pretty_midi.PrettyMIDI.get_piano_roll",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_بيتس": "pretty_midi.pretty_midi.PrettyMIDI.get_beats",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_بيتش_كلاس_ترانسيتيون_ماتريكس": "pretty_midi.pretty_midi.PrettyMIDI.get_pitch_class_transition_matrix",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_بيتش_كلاس_هيستوجرام": "pretty_midi.pretty_midi.PrettyMIDI.get_pitch_class_histogram",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_تشروما": "pretty_midi.pretty_midi.PrettyMIDI.get_chroma",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_تيمبو_تشانجيس": "pretty_midi.pretty_midi.PrettyMIDI.get_tempo_changes",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_دونبيتس": "pretty_midi.pretty_midi.PrettyMIDI.get_downbeats",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_نهاية_وقت": "pretty_midi.pretty_midi.PrettyMIDI.get_end_time",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_ونسيتس": "pretty_midi.pretty_midi.PrettyMIDI.get_onsets",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_جلب_ينتيرفالس_اند_بيتشيس": "pretty_midi.pretty_midi.PrettyMIDI.get_intervals_and_pitches",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_سينثيسيز": "pretty_midi.pretty_midi.PrettyMIDI.synthesize",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_فلويدسينث": "pretty_midi.pretty_midi.PrettyMIDI.fluidsynth",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_كروب": "pretty_midi.pretty_midi.PrettyMIDI.crop",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_وقت_إلى_تيك": "pretty_midi.pretty_midi.PrettyMIDI.time_to_tick",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_يستيمات_بيت_بدء": "pretty_midi.pretty_midi.PrettyMIDI.estimate_beat_start",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_يستيمات_تيمبو": "pretty_midi.pretty_midi.PrettyMIDI.estimate_tempo",
    "بريتي_ميدي_بريتي_ميدي_بريتي_MIDI_يستيمات_تيمبي": "pretty_midi.pretty_midi.PrettyMIDI.estimate_tempi",
    "بريتي_ميدي_فلويدسينث_جلب_فلويدسينث_ينستانك": "pretty_midi.fluidsynth.get_fluidsynth_instance",
    "بريتي_ميدي_كونتينيرس_بيتش_بيند": "pretty_midi.containers.PitchBend",
    "بريتي_ميدي_كونتينيرس_كونترول_تشانج": "pretty_midi.containers.ControlChange",
    "بريتي_ميدي_كونتينيرس_ليريك": "pretty_midi.containers.Lyric",
    "بريتي_ميدي_كونتينيرس_مفتاح_سيجناتور": "pretty_midi.containers.KeySignature",
    "بريتي_ميدي_كونتينيرس_نص": "pretty_midi.containers.Text",
    "بريتي_ميدي_كونتينيرس_نوت": "pretty_midi.containers.Note",
    "بريتي_ميدي_كونتينيرس_نوت_جلب_دوراتيون": "pretty_midi.containers.Note.get_duration",
    "بريتي_ميدي_كونتينيرس_وقت_سيجناتور": "pretty_midi.containers.TimeSignature",
    "بريتي_ميدي_وتيليتيس_بروجرام_إلى_ينسترومينت_اسم": "pretty_midi.utilities.program_to_instrument_name",
    "بريتي_ميدي_وتيليتيس_بروجرام_إلى_ينسترومينت_كلاس": "pretty_midi.utilities.program_to_instrument_class",
    "بريتي_ميدي_وتيليتيس_بيتش_بيند_إلى_سيميتونيس": "pretty_midi.utilities.pitch_bend_to_semitones",
    "بريتي_ميدي_وتيليتيس_دروم_اسم_إلى_نوت_رقم": "pretty_midi.utilities.drum_name_to_note_number",
    "بريتي_ميدي_وتيليتيس_سيميتونيس_إلى_بيتش_بيند": "pretty_midi.utilities.semitones_to_pitch_bend",
    "بريتي_ميدي_وتيليتيس_قبم_إلى_بم": "pretty_midi.utilities.qpm_to_bpm",
    "بريتي_ميدي_وتيليتيس_مفتاح_اسم_إلى_مفتاح_رقم": "pretty_midi.utilities.key_name_to_key_number",
    "بريتي_ميدي_وتيليتيس_مفتاح_رقم_إلى_مفتاح_اسم": "pretty_midi.utilities.key_number_to_key_name",
    "بريتي_ميدي_وتيليتيس_مفتاح_رقم_إلى_نمط_اكسيدينتالس": "pretty_midi.utilities.key_number_to_mode_accidentals",
    "بريتي_ميدي_وتيليتيس_نمط_اكسيدينتالس_إلى_مفتاح_رقم": "pretty_midi.utilities.mode_accidentals_to_key_number",
    "بريتي_ميدي_وتيليتيس_نوت_اسم_إلى_رقم": "pretty_midi.utilities.note_name_to_number",
    "بريتي_ميدي_وتيليتيس_نوت_رقم_إلى_اسم": "pretty_midi.utilities.note_number_to_name",
    "بريتي_ميدي_وتيليتيس_نوت_رقم_إلى_دروم_اسم": "pretty_midi.utilities.note_number_to_drum_name",
    "بريتي_ميدي_وتيليتيس_نوت_رقم_إلى_هز": "pretty_midi.utilities.note_number_to_hz",
    "بريتي_ميدي_وتيليتيس_هز_إلى_نوت_رقم": "pretty_midi.utilities.hz_to_note_number",
    "بريتي_ميدي_وتيليتيس_ينسترومينت_اسم_إلى_بروجرام": "pretty_midi.utilities.instrument_name_to_program",
    "بريتي_ميدي_ينسترومينت_ينسترومينت": "pretty_midi.instrument.Instrument",
    "بريتي_ميدي_ينسترومينت_ينسترومينت_احذف_ينفاليد_نوتيس": "pretty_midi.instrument.Instrument.remove_invalid_notes",
    "بريتي_ميدي_ينسترومينت_ينسترومينت_جلب_بيانو_رول": "pretty_midi.instrument.Instrument.get_piano_roll",
    "بريتي_ميدي_ينسترومينت_ينسترومينت_جلب_بيتش_كلاس_ترانسيتيون_ماتريكس": "pretty_midi.instrument.Instrument.get_pitch_class_transition_matrix",
    "بريتي_ميدي_ينسترومينت_ينسترومينت_جلب_بيتش_كلاس_هيستوجرام": "pretty_midi.instrument.Instrument.get_pitch_class_histogram",
    "بريتي_ميدي_ينسترومينت_ينسترومينت_جلب_تشروما": "pretty_midi.instrument.Instrument.get_chroma",
    "بريتي_ميدي_ينسترومينت_ينسترومينت_جلب_نهاية_وقت": "pretty_midi.instrument.Instrument.get_end_time",
    "بريتي_ميدي_ينسترومينت_ينسترومينت_جلب_ونسيتس": "pretty_midi.instrument.Instrument.get_onsets",
    "بريتي_ميدي_ينسترومينت_ينسترومينت_سينثيسيز": "pretty_midi.instrument.Instrument.synthesize",
    "بريتي_ميدي_ينسترومينت_ينسترومينت_فلويدسينث": "pretty_midi.instrument.Instrument.fluidsynth",
}

PRETTY_MIDI_CONSTS = {
    "بريتي_ميدي_MAX_TICK": "pretty_midi.MAX_TICK",
    "بريتي_ميدي_بريتي_ميدي_MAX_TICK": "pretty_midi.pretty_midi.MAX_TICK",
    "بريتي_ميدي_فلويدسينث_افتراضي_SF2": "pretty_midi.fluidsynth.DEFAULT_SF2",
    "بريتي_ميدي_فلويدسينث_افتراضي_عينة_RATE": "pretty_midi.fluidsynth.DEFAULT_SAMPLE_RATE",
}

IMPORT_MODULES = ['pretty_midi', 'pretty_midi.containers', 'pretty_midi.fluidsynth', 'pretty_midi.instrument', 'pretty_midi.pretty_midi', 'pretty_midi.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:pretty_midi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRETTY_MIDI_HELP = [
    "# pretty_midi - مكتبة pretty_midi للغة APL",
]

_PRETTY_MIDI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pretty_midi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRETTY_MIDI_CONSTS:
        return PRETTY_MIDI_CONSTS[word]
    if word in PRETTY_MIDI_FUNCS:
        return PRETTY_MIDI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRETTY_MIDI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRETTY_MIDI_TOKEN.sub(_pretty_midi_replace, text)
