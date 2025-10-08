class myInfo:
    def __init__(self, name, hobby, age, major):
        self.name = name
        self.hobby = hobby
        self.age = age
        self.major = major
    def food(self, food):
        print(f"{self.name} is currently eating an {food}")
    def currentAction(self):
        print(f"He is currently {self.hobby}")
    def studyingCurrent(self):
        print(f"{self.name} is currently majoring in {self.major}")
    def completeInfo(self, food):
        print(f"{self.name} is currently studying as a {self.major} his hobbies include {self.hobby} and he is currently eating {food}")

expo = myInfo("Renji", "cooking", 29, "Computer Science")

expo.food("Apple")
expo.currentAction()
expo.studyingCurrent()
expo.completeInfo("BBQ")
