class VaishnoviOasis :

    """constructor"""
    def __init__(self, color , balcony):
        self.color = color
        self.balcony = balcony

    def club_house(self):
        print("It has 4 stroeys")
        
    def swimming_pool(self , size):
        print ("Swimming pool is 20ft wide")
    
    """My_home storing the object """
my_home =  VaishnoviOasis(color= "white", balcony = 240 )
print (my_home)
my_home.swimming_pool(45);
my_home.club_house();
print (my_home.color)
print (my_home.balcony)