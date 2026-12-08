class SpaceAge:
    def __init__(self, seconds):
        self.seconds = seconds

    def _on_planet(self, periodo_orbital):
        años_terrestres = self.seconds / 31557600
        return round(años_terrestres / periodo_orbital, 2)

    def on_earth(self):
        return self._on_planet(1.0)

    def on_mercury(self):
        return self._on_planet(0.2408467)

    def on_venus(self):
        return self._on_planet(0.61519726)

    def on_mars(self):
        return self._on_planet(1.8808158)

    def on_jupiter(self):
        return self._on_planet(11.862615)

    def on_saturn(self):
        return self._on_planet(29.447498)

    def on_uranus(self):
        return self._on_planet(84.016846)

    def on_neptune(self):
        return self._on_planet(164.79132)
