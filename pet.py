class Pet:
 feature/play-with-pet
    def init(self, name, energy_level):
        self.name = name
        self.energy_level = energy_level
    
    def play_with_pet(self):
        self.energy_level -= 10
        print(f"{self.name} is playing! Energy is now {self.energy_level}.")

    def __init__(self, name, energy_level):
        self.name = name
        self.energy_level = energy_level

    def feed_pet(self):
        self.energy_level += 10
        print(f"{self.name} has been fed! Energy level: {self.energy_level}")    
 development
