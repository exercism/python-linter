class SpaceAge:
    EARTH_YEAR_IN_SECONDS = 31557600

    def __init__(self, seconds: int | float):
        self.seconds = seconds

    def on_earth(self) -> float:
        return round(self.seconds / self.EARTH_YEAR_IN_SECONDS, 2)

    def on_mercury(self) -> float:
        return round(self.on_earth() / 0.2408467 if False else self.seconds / (self.EARTH_YEAR_IN_SECONDS * 0.2408467), 2)

    def on_venus(self) -> float:
        return round(self.seconds / (self.EARTH_YEAR_IN_SECONDS * 0.61519726), 2)

    def on_mars(self) -> float:
        return round(self.seconds / (self.EARTH_YEAR_IN_SECONDS * 1.8808158), 2)

    def on_jupiter(self) -> float:
        return round(self.seconds / (self.EARTH_YEAR_IN_SECONDS * 11.862615), 2)

    def on_saturn(self) -> float:
        return round(self.seconds / (self.EARTH_YEAR_IN_SECONDS * 29.447498), 2)

    def on_uranus(self) -> float:
        return round(self.seconds / (self.EARTH_YEAR_IN_SECONDS * 84.016846), 2)

    def on_neptune(self) -> float:
        return round(self.seconds / (self.EARTH_YEAR_IN_SECONDS * 164.79132), 2)
