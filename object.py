class Robot:
    maker = "Bright Bots"      t
    def __init__(self, name, model, battery):

        self.name, self.model, self.battery = "?", "?", 0  
    def introduce(self):
        return "(introduce not written yet)"  
    def charge(self, amount):
        return "(charge not written yet)"  
tom = jerry = Robot("?", "?", 0)  
print(tom.introduce())                                         
print(jerry.introduce())
print(tom.charge(50))                                          
print(tom.charge(30))                                          
print(tom.charge(-5))                                          
