orbital = {
    "Mercury" :	 0.2408467,
    "Venus"   :	 0.61519726,
    "Earth"   :	 1.0,
    "Mars"    :	 1.8808158,
    "Jupiter" :	 11.862615,
    "Saturn"  :	 29.447498,
    "Uranus"  :	 84.016846,
    "Neptune" :	 164.79132
}


class SpaceAge:
    def __init__(self, seconds):
        self.seconds = seconds
        
        self.mercury = self.convert("Mercury")
        self.venus = self.convert("Venus")
        self.earth = self.convert("Earth")
        self.mars = self.convert("Mars")
        self.jupiter = self.convert("Jupiter")
        self.saturn = self.convert("Saturn")
        self.uranus = self.convert("Uranus")
        self.neptune = self.convert("Neptune")
        
    def convert(self, astre):
        ratio = orbital[astre]
        one_year = ratio * 365.25 * 24 * 60 * 60
        number = self.seconds / one_year
        return round(number, 2)
        
    def on_mercury(self):
        return self.mercury
    def on_venus(self):
        return self.venus
    def on_earth(self):
        return self.earth
    def on_mars(self):
        return self.mars
    def on_jupiter(self):
        return self.jupiter
    def on_saturn(self):
        return self.saturn
    def on_uranus(self):
        return self.uranus
    def on_neptune(self):
        return self.neptune







        
        