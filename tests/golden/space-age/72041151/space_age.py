class SpaceAge:
    def __init__(self, seconds):
        self.seconds = seconds

        self.on_earth = lambda: round(seconds / 31557600, 2)
        self.on_mercury = lambda: round(seconds / (31557600 * 0.2408467), 2)
        self.on_venus = lambda: round(seconds / (31557600 * 0.61519726), 2)
        self.on_mars = lambda: round(seconds / (31557600 * 1.8808158), 2)
        self.on_jupiter = lambda: round(seconds / (31557600 * 11.862615), 2)
        self.on_saturn = lambda: round(seconds / (31557600 * 29.447498), 2)
        self.on_uranus = lambda: round(seconds / (31557600 * 84.016846), 2)
        self.on_neptune = lambda: round(seconds / (31557600 * 164.79132), 2)