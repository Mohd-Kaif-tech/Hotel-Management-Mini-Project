import pysql

class Hotel_Management:

    count_room_no=0

    def __init__(
            self,
            name="",
            address="",
            aadhar="",
            in_date="",
            out_date="",
            r_no=0,
            r_rent=0,
            rest_bill=0,
            laundry_bill=0,
            game_bill=0,
            hm=0
    ):
        
        print(" *** Welcome to Aashiyana! *** ")
        self.name=name
        self.address=address
        self.aadhar=aadhar
        self.in_date=in_date
        self.out_date=out_date
        self.r_no=Hotel_Management.count_room_no + 1
        Hotel_Management.count_room_no = Hotel_Management.count_room_no + 1
        self.r_rent=r_rent
        self.rest_bill=rest_bill
        self.laundry_bill=laundry_bill
        self.game_bill=game_bill
        self.hm=hm

    def inputdata(self):
        self.name=input("Enter your name: ")
        self.aadhar=input("Enter Your Aadhar Number: ")
        self.address=input("Enter your Address: ")
        self.in_date=input("Enter check in Date: ")
        self.out_date=input("Enter check out Date: ")
        print(f"Your Room no: {self.r_no} \n")

    def roomrent(self):
        print("We Have Following Rooms Available!")
        print("1. Dulexe Room --price 6000/- Per Night")
        print("2. Studio Room --price 4500/- Per Night")
        print("3. Standard Room --price 3000/- Per Night")
        x=int(input("Enter your Choice Please: "))
        n=int(input("Enter How many Nights you want to stay: "))

        if x==1:
            print("Greate Choice! You have Opted Dulexe Room.")
            self.r_rent= 6000 * n
        elif x==2:
            print("Greate Choice! You have Opted Studio Room")
            self.r_rent= 4500 * n
        elif x==3:
            print("Greate Choice! You have Opted Standard Room")
            self.r_rent= 3000 * n
        else:
            print("Please Select Room...")
        print(f"Your Room Rent is: {self.r_rent}")

    def restaurantbill(self):
        print("*** RESTAURANT MENU! ***")

        print("""
1. Chapati ---Rs.10-per unit,
2. Water ---Rs.20,
3. Rice ---Rs.50,
4. Dal Fry ---Rs.70,
5. Chi.Pulao ---Rs.120,
6. Chi.Biryani ---Rs.150,
7. Butter Chicken ---Rs.180,
8. Exit """)
        
        item=int(input("Enter your Choice! : "))
        qunatity=int(input("Enter Quantity: "))

        for i in range(1,9):
            if item==1:
                self.rest_bill= 10 * qunatity
            elif item==2:
                self.rest_bill= 20 * qunatity
            elif item==3:
                self.rest_bill= 50 * qunatity
            elif item==4:
                self.rest_bill= 70 * qunatity
            elif item==5:
                self.rest_bill= 120 * qunatity
            elif item==6:
                self.rest_bill= 150 * qunatity
            elif item==7:
                self.rest_bill= 180 * qunatity
            elif item==8:
                break
            else:
                print("Invatid Option, Select Between 1 to 8 ")
        print(f"Your Total Food Cost is Rs. {self.rest_bill}")

    def laundrybill(self):
        print("*** Laundry INDEX!***")

       
        print("""1. Shoe Cleaning (1 Pair) ---Rs.250,\n
              2. Dress Dry Cleaning (1 Pair) ---Rs.100,\n
              3. Dress Cleaning (1 Pair) ---Rs.50,\n
              4.Exit """)

        dress_type=int(input("Enter Service Type : "))
        pairs=int(input("Enter Pairs: "))
        for i in range(1,5):
            if dress_type==1:
                self.laundry_bill= 250 * pairs
            elif dress_type==2:
                self.laundry_bill= 100 * pairs
            elif dress_type==3:
                self.laundry_bill= 50 * pairs
            elif dress_type==4:
                break
            else:
                print("Invatid Option, Select Between 1 to 4 ")
        print(f"Your Total Laundry Cost is Rs. {self.laundry_bill} \n")
        
        
    def gamebill(self):
        print("*** Gaming Station ***")

        print("""1. GTA Vice City (1 Hour) ---Rs.500,\n
              2. Football (1 Hour) ---Rs.1000,\n
              3. Chess (1 Hour) ---Rs.500,\n
              4. Cricket (2 Hour) ---Rs.1200,\n
              5. Table Tennis (1 Hour) ---Rs.700,\n
              6. Exit """)

        game=int(input("Enter Your Game: "))
        hour=int(input("Enter Hours: "))
        for i in range(1,7):
            if game==1:
                self.game_bill= 500 * hour
            elif game==2:
                self.game_bill= 1000 * hour
            elif game==3:
                self.game_bill= 500 * hour
            elif game==4:
                self.game_bill= 1200 * hour
            elif game==5:
                self.game_bill= 700 * hour
            elif game==6:
                break
            else:
                print("Invatid Option, Select Between 1 to 6 ")
        print(f"Your Total Game Cost is Rs. {self.game_bill} \n")

    def display(self):
        print("*** Hotel Aashiyana Bill ***")
        print("Customer Details: ")
        print(f"Name: {self.name}")
        print(f"Aadhar Number: {self.aadhar}")
        print(f"Adderss: {self.address}")
        print(f"Check In Date: {self.in_date}")
        print(f"Checkout Date: {self.out_date}")
        print(f"Total Room Cost: {self.rest_bill} ")
        print(f"Total Food Cost: {self.rest_bill}")
        print(f"Total Laundry Cost: {self.laundry_bill}")
        print(f"Total Gaming Cost: {self.game_bill}")
        total_amount=self.r_rent + self.rest_bill + self.laundry_bill + self.game_bill
        print(f"The Grand Total is: {total_amount}")

def main():
        room =[]
        hm=None
        for i in range(1,9):
            print("1. Enter Customer Details: ")
            print("2. Calculate Room Cost: ")
            print("3. Calculate Food Cost: ")
            print("4. Calculate Laundry Cost: ")
            print("5. Calculate Gaming Cost: ")
            print("6. Grand Total: ")
            print("7. Rooms Booked")
            print("8. EXIT")

            option=int(input("Enter your Choice: "))
            

            if option == 1:
                hm=Hotel_Management()
                hm.inputdata()
                room.append(hm.r_no)
                

            elif option == 2:
                try:
                    hm.roomrent()
                except Exception as e:
                    print("Please Enter Customer Data First")

            elif option == 3:
                try:
                    hm.restaurantbill()
                except Exception as e:
                    print("Please Enter Customer Data First")

            elif option == 4:
                try:
                    hm.laundrybill()
                except Exception as e:
                    print("Please Enter Customer Data First")

            elif option == 5:
                try:
                    hm.gamebill()
                except Exception as e:
                    print("Please Enter Customer Data First")

            elif option == 6:
                try:
                    hm.display()
                except Exception as e:
                    print("Please Enter Customer Data First")

            elif option == 7:
                print(room) if len(room) > 0 else print("All Rooms Available!")
            
            elif option == 8:
                break
if __name__ == "__main__":
        main()