
SHARP_NOTES = [
    "A", "A#", "B", "C", "C#", "D",
    "D#", "E", "F", "F#", "G", "G#"
]

FLAT_NOTES = [
    "A", "Bb", "B", "C", "Db", "D",
    "Eb", "E", "F", "Gb", "G", "Ab"
]

FLAT_TONICS = {
    "F", "Bb", "Eb", "Ab", "Db", "Gb",
    "d", "g", "c", "f", "bb", "eb"
}


class Scale:

    def __init__(self, tonic):
        self.notes = (
            FLAT_NOTES if tonic in FLAT_TONICS
            else SHARP_NOTES
        )

        if tonic.islower() and len(tonic) == 1:
            self.tonic = tonic.upper()
        elif tonic.lower() in {"bb", "eb"}:
            self.tonic = tonic[0].upper() + "b"
        else:
            self.tonic = tonic[0].upper() + tonic[1:]

    def chromatic(self):
        start = self.notes.index(self.tonic)
        return self.notes[start:] + self.notes[:start]

    def interval(self, intervals):
        position = self.notes.index(self.tonic)
        result = [self.tonic]

        for step in intervals:
            if step == "m":
                position += 1
            elif step == "M":
                position += 2
            elif step == "A":
                position += 3

            position %= 12
            result.append(self.notes[position])

        return result
