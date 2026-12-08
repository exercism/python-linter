class Clock:
    def __init__(self, hour, minute):
        self.hour = hour
        self.minute = minute
        self.sum_minute = (hour * 60 + minute) % 1440
        self.norm_hour = self.sum_minute // 60
        self.norm_minute = self.sum_minute - self.norm_hour * 60

    def __repr__(self):
        return f"Clock({self.norm_hour}, {self.norm_minute})"

    def __str__(self):
        return f"{self.norm_hour:02d}:{self.norm_minute:02d}"

    def __eq__(self, other):
        if self.sum_minute == other.sum_minute:
            return True
        return False

    def __add__(self, minutes):
        added_sum_minute = (self.sum_minute + minutes)%1440
        added_norm_hour = added_sum_minute // 60
        added_norm_minute = added_sum_minute - added_norm_hour * 60
        return f"{added_norm_hour:02d}:{added_norm_minute:02d}"

    def __sub__(self, minutes):
        subed_sum_minute = (self.sum_minute - minutes)%1440
        subed_norm_hour = subed_sum_minute // 60
        subed_norm_minute = subed_sum_minute - subed_norm_hour * 60
        return f"{subed_norm_hour:02d}:{subed_norm_minute:02d}"
