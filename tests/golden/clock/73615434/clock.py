class Clock:
    def __init__(self, hour, minute):
        self.minute = minute % 60
        self.hour = (hour + minute // 60) % 24

    def __repr__(self):
        return f"Clock({self.hour}, {self.minute})"

    def __str__(self):
        return f"{self.hour:02}:{self.minute:02}"

    def __eq__(self, other):
        return (
            isinstance(other, Clock)
            and self.hour == other.hour
            and self.minute == other.minute
        )

    def __add__(self, minutes):
        new_minutes = self.minute + minutes
        self.minute = new_minutes % 60
        new_hours = self.hour + new_minutes // 60
        self.hour = new_hours % 24

        return self

    def __sub__(self, minutes):
        total = self.hour * 60 + self.minute
        new_minutes = (total - minutes) % 1440
        if new_minutes < 0:
            new_minutes += 1440
        self.hour = new_minutes // 60
        self.minute = new_minutes % 60
        return self