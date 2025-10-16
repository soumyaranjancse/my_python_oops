class Fraction:
    def __init__(self,n,d):
        self.num = n
        self.den = d

    def __str__(self):
        return "{}/{}".format(self.num, self.den)

    def __add__(self,others):
        temp_num = (self.num * others.den) + (others.num * self.den)
        temp_den = self.den * others.den
        return "{}/{}".format(temp_num,temp_den)
    
    def __sub__(self,others):
        temp_num = (self.num * others.den) - (others.num * self.den)
        temp_den = self.den * others.den
        return "{}/{}".format(temp_num,temp_den)

    def __mul__(self,others):
        temp_num = self.num * others.num
        temp_den = self.num * others.num
        return "{}/{}".format(temp_num,temp_den)

    def __truediv__(self,others):
        temp_num = self.num * others.den
        temp_den = self.den * others.num
        return "{}/{}".format(temp_num,temp_den)
        

        
 
