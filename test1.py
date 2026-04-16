import pymysql as db
import itertools


# def restaurantbill():
con=db.connect(
        host="localhost",
        user="root",
        password="Lenovo@65",
        database="Hotel_Management"
)
print("*** RESTAURANT MENU! ***")

customer=itertools.count(10)
print("""
1. Chapati ---Rs.10-per unit,
2. Water ---Rs.20,
3. Rice ---Rs.50,
4. Dal Fry ---Rs.70,
5. Chi.Pulao ---Rs.120,
6. Chi.Biryani ---Rs.150,
7. Butter Chicken ---Rs.180,
8. Get Bill """)
        
rest_bill=0

        
while 1:

        item=int(input("Enter your Choice! : "))
                                
                        
        if item==1:
                                        food_name="Chapati"
                                        qunatity=int(input("Enter Quantity: "))
                                        rest_bill= rest_bill + 10 * qunatity
        elif item==2:
                                        food_name="Water"                               
                                        qunatity=int(input("Enter Quantity: "))
                                        rest_bill= rest_bill + 20 * qunatity
        elif item==3:
                                        food_name="Rice"

                                        qunatity=int(input("Enter Quantity: "))
                                        rest_bill= rest_bill +  50 * qunatity
        elif item==4:
                                        food_name="Dal Fry"
                                        qunatity=int(input("Enter Quantity: "))
                                        rest_bill= rest_bill + 70 * qunatity
        elif item==5:
                                        food_name="Chicken Pulao"
                                        qunatity=int(input("Enter Quantity: "))
                                        rest_bill= rest_bill + 120 * qunatity
        elif item==6:
                                        food_name="Chicken Biryani"
                                        qunatity=int(input("Enter Quantity: "))
                                        rest_bill= rest_bill + 150 * qunatity
        elif item==7:
                                        food_name="Butter Chicken"
                                        qunatity=int(input("Enter Quantity: "))
                                        rest_bill= rest_bill + 180 * qunatity
        elif item==9:
                         break

        else:
                        print("Invalid Option, Select Between 1 to 8 ")
                        
        print(f"Your Total Food Cost is Rs. {rest_bill}")
try:
                with con.cursor() as cursor:
                        sql_insert="Insert into FoodDetails (food_id,food,price) Values (%s,%s,%s)"
                        cursor.execute(sql_insert,(next(customer),food_name,rest_bill))

                con.commit()
                print("Inserted Successfully")

except Exception as e:
    con.rollback()
    print(f"An Error Occurred: {e}")

finally:
        con.close()
# restaurantbill()