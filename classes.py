class Robot:
    type = "friendly bot"

    def __init__(self, naam, creator):
        self.name = naam
        self.creator = creator  

    def say(self): 
        return f"{self.name} hi, it's your friendly bot!"  
    
Robot1 = Robot("loki", "MTR")
Robot2 = Robot("adams", "MTR")

print(Robot1.creator)
print(Robot2.creator)

print(Robot1.say())   

