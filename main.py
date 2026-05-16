class Money:
    def __init__(self, countW=100, countNW=0):
        self.countW = countW
        self.countNW = countNW
        
    @property
    def countW(self):
        return self._countW
    
    @property
    def countNW(self):
        return self._countNW
    
    @countW.setter
    def countW(self,value):
        if (value < 0):
            raise ValueError("Value of singer cannot be zero!")
        else:   
            self._countW = value
        
    @countNW.setter
    def countNW(self,value):
        if (value < 0):
            raise ValueError("Value of singer cannot be zero!")
        else:   
            self._countNW = value
        
    def __add__(self,other):
        if (self.countNW > 99):
            self.countW += self.countNW // 100
            self.countNW =  self.countNW - (self.countNW // 100)*100
        if (other.countNW > 99):
            other.countW += other.countNW // 100
            other.countNW =  other.countNW - (other.countNW // 100)*100  
            
        total_self = self.countW + (self.countNW / 100)
        total_other = other.countW + (other.countNW / 100)
        
        return round(float(total_self + total_other), 2)
    
    def __sub__(self, other):
        if self.countNW > 99:
            self.countW += self.countNW // 100
            self.countNW = self.countNW - (self.countNW // 100) * 100
        if other.countNW > 99:
            other.countW += other.countNW // 100
            other.countNW = other.countNW - (other.countNW // 100) * 100  
            
        total_self = self.countW + (self.countNW / 100)
        total_other = other.countW + (other.countNW / 100)
        
        return round(float(total_self - total_other), 2)
    
m1 = Money(100, 12054)
m2 = Money(100,50)

print(m1+m2)
        
        
        
class Product:
    def __init__(self, price_money: Money, name="Milk"):
        self.name = name
        self.price = price_money
        
    def reduce_price(self, countW, countNW=0):
        discount = Money(countW, countNW)
        new_price_float = self.price - discount
        
        self.price.countW = int(new_price_float)
        self.price.countNW = int(round((new_price_float - int(new_price_float)) * 100))
        
    def __str__(self):
        return (f"Product: {self.name} | Price: {self.price.countW + (self.price.countNW / 100)}")
    
m = Money(150, 120)
product = Product(m,"Phone")
print(product)

product.reduce_price(20, 50)
print(product)    