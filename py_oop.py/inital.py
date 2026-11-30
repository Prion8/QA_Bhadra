class car:
    def __init__(self,number,name):
        self.number=number
        self.name=name

    def print_name(self):
        print("Hello my car name is", self.name) 

    def print_number(self):
            print("Hello my car number is", self.number)       



car1=car("8888","prada")          
car1.print_name()
car1.print_number()      