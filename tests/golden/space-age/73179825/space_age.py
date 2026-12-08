class SpaceAge:
    def __init__(self, seconds):
        self.seconds=seconds/24/60/60

    def on_earth(self):
        self.age=self.seconds/365.25
        return round(self.age,2)

    def on_mercury(self):
        self.age=self.seconds/365.25/0.2408467
        return round(self.age,2)

    def on_venus(self):
        self.age=self.seconds/365.25/0.61519726
        return round(self.age,2)

    def on_mars(self):
        self.age=self.seconds/365.25/1.8808158
        return round(self.age,2)

    def on_jupiter(self):
        self.age=self.seconds/365.25/11.862615
        return round(self.age,2)

    def on_saturn(self):
        self.age=self.seconds/365.25/29.447498
        return round(self.age,2)

    def on_uranus(self):
        self.age=self.seconds/365.25/84.016846
        return round(self.age,2)

    def on_neptune(self):
        self.age=self.seconds/365.25/164.79132
        return round(self.age,2)