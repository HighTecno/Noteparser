import xml.etree.ElementTree as ET

tree = ET.parse("score.musicxml")
root = tree.getroot()


parts = root.findall("part")
for part in parts:
    for measure in part.findall("measure"):
        for note in measure.findall("note"):
            tick = note.findtext("duration")
            pitch_el = note.find("pitch")
            if pitch_el is not None:
                step = pitch_el.findtext("step")
                octave = pitch_el.findtext("octave")
                pitch_str = step + octave