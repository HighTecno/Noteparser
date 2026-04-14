from dataclasses import dataclass
import xml.etree.ElementTree as ET
import os

script_dir = os.path.dirname(__file__)
tree = ET.parse(os.path.join(script_dir, "score.musicxml"))
root = tree.getroot()

parts = root.findall("part")  # define FIRST

for part in parts:
    print("part:", part.get("id"))
    for measure in part.findall("measure"):
        print("  measure:", measure.get("number"))
        tick = 0
        for note in measure.findall("note"):
            is_chord = note.find("chord") is not None
            duration = int(note.findtext("duration"))
            pitch_el = note.find("pitch")
            pitch_str = []
            if pitch_el is not None:
                step = pitch_el.findtext("step")
                octave = pitch_el.findtext("octave")
                pitch_str = [step + octave]
            if not is_chord:
                tick = tick + duration
            print(tick, pitch_str, duration)
@dataclass
class Event:
    tick: int
    pitch: list[str]
    duration: int
    measure: int
    part: str
    event_index: int
    voices: int