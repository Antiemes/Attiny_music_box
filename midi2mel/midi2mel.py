import mido

#NOTE_NAMES = ["C", "Cis", "D", "Dis", "E", "F", "Fis", "G", "Gis", "A", "As", "B"]

NOTE_NAMES = ["A", "B", "H", "C", "Cis", "D", "Dis", "E", "F", "Fis", "G", "Gis"]

def midi_to_note_name(note_num: int) -> str:
    octave = (note_num // 12) - 3
    name = NOTE_NAMES[note_num % 12]
    return f"{name}{octave}"

mid = mido.MidiFile("Spirited Away - Itsumo Nando Demo.mid")

#print(f"Total tracks: {len(mid.tracks)}")
#for idx, track in enumerate(mid.tracks):
#    print(f"  Track {idx}: {track.name or '(unnamed)'} ({len(track)} messages)")

# Change MELODY_TRACK_INDEX to 0 or 1 after checking the list above
MELODY_TRACK_INDEX = 0
melody_track = mid.tracks[MELODY_TRACK_INDEX]

notes = {}
current_tick = 0
for msg in melody_track:
    current_tick += msg.time
    if msg.type == "note_on" and msg.velocity > 0:
        note_str = midi_to_note_name(msg.note + 3)
        notes.setdefault(current_tick, "")
        notes[current_tick] += " " + note_str

for i, j in notes.items():
    print(f"{(i - 2400) // 3}{j}")

print(f"{current_tick + 120} EoS")

