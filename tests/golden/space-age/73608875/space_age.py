class SpaceAge:
    def __init__(self, seconds):
        self.second = seconds
    def years(self,planet):
        translate={
            "Mercury":0.2408467,
            "Venus":0.61519726,
            "Earth":1.0,
            "Mars":1.8808158,
            "Jupiter":11.862615,
            "Saturn":29.447498,
            "Uranus":84.016846,
            "Neptune":164.79132
        }
        return round(self.second / 31557600 /translate[planet],2)
        
for planet in ("Earth", "Mercury", "Venus", "Mars","Jupiter",                     "Saturn", "Uranus", "Neptune"):
    
    setattr(SpaceAge,"on_" + planet.lower(),lambda self,p= planet:                         self.years(p))
