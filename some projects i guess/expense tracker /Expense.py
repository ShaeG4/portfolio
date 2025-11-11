#storing expense information 
class expense:
    #creaitng a constructor method with aruments name, catagory and amount
    def __init__(self,name,catagory,amount)-> None:
        self.name = name
        self.catagory = catagory
        self.amount = amount
        
