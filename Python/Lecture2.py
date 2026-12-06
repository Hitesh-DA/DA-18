# quantity = 10
# price = 2500

# sales = quantity * price

# print("Total Sales:", sales)

# result = 17 % 5
# print(result)

# sales = 50000

# print(sales > 40000)
# print(sales < 40000)
# print(sales >= 50000)
# print(sales == 50000)
# print(sales != 50000)


# age = 25
# salary = 50000

# print(age >= 18 and salary >= 30000)


# sales = 30000
# profit = 5000

# print(sales > 50000 or profit > 1000)


# is_active = True

# print(not is_active)


# sales = 50000
# sales += 10000

# print(sales)


# sales = 75000

# if sales > 50000:
#     print("High Sales")


# sales = 30000

# if sales > 50000:
#     print("High Sales")
# else:
#     print("Low Sales")


# sales = 85000

# if sales >= 100000:
#     print("Excellent")
# elif sales >= 75000:
#     print("Good")
# elif sales >= 50000:
#     print("Average")
# else:
#     print("Poor")


# sales = 100000
# profit = 25000

# if sales >= 100000 and profit >= 20000:
#     print("High Performing Order")


# amount = 75000

# if amount >= 100000:
#     discount = 20
# elif amount >= 50000:
#     discount = 10
# else:
#     discount = 5

# print("Discount:", discount, "%")



# marks = float(input("Enter marks: "))

# if marks >= 90:
#     print("Grade A")
# elif marks >= 75:
#     print("Grade B")
# elif marks >= 60:
#     print("Grade C")
# elif marks >= 35:
#     print("Grade D")
# else:
#     print("Fail")



# sales = float(input("Enter sales: "))
# cost = float(input("Enter cost: "))

# profit = sales - cost
# profit_percentage = (profit / sales) * 100

# if sales >= 100000 and profit >= 20000:
#     performance = "Excellent"
# elif sales >= 75000:
#     performance = "Good"
# elif sales >= 50000:
#     performance = "Average"
# else:
#     performance = "Poor"

# print("Sales:", sales)
# print("Cost:", cost)
# print("Profit:", profit)
# print("Profit %:", profit_percentage)
# print("Performance:", performance)


#Task1
# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive Number")
# elif num < 0:
#     print("Negative Number")
# else:
#     print("Zero")


#Task2
# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd Number")


#Task3
# sales = int(input("Enter sales amount: "))

# if sales >= 100000:
#     print("Excellent")
# elif sales >= 75000:
#     print("Good")
# elif sales >= 50000:
#     print("Average")
# else:
#     print("Poor")


#Task4
# sales = float(input("Enter sales amount: "))
# cost = float(input("Enter cost amount: "))

# if sales > cost:
#     profit = sales - cost
#     print("Profit =", profit)

# elif sales < cost:
#     loss = cost - sales
#     print("Loss =", loss)

# else:
#     print("No Profit No Loss")



#Task5
# purchase = float(input("Enter purchase amount: "))

# if purchase >= 100000:
#     print("Premium Customer")

# elif purchase >= 50000:
#     print("Gold Customer")

# elif purchase >= 25000:
#     print("Silver Customer")

# else:
#     print("Regular Customer")



#Task6


# amount = float(input("Enter purchase amount: "))

# if amount >= 100000:
#     discount = 20

# elif amount >= 50000:
#     discount = 10

# elif amount >= 25000:
#     discount = 5

# else:
#     discount = 0

# discount_amount = amount * discount / 100
# final_amount = amount - discount_amount

# print("Purchase Amount:", amount)
# print("Discount:", discount, "%")
# print("Discount Amount:", discount_amount)
# print("Final Amount:", final_amount)



#Task7


# sales = float(input("Enter employee sales: "))
# profit = float(input("Enter employee profit: "))

# if sales >= 100000 and profit >= 20000:
#     print("Bonus Eligible")
# else:
#     print("Not Eligible")


#Task8


# age = int(input("Enter customer age: "))

# if age >= 18 and age <= 100:
#     print("Valid")
# else:
#     print("Invalid")


#Task9


# marks = int(input("Enter student marks: "))

# if marks >= 90:
#     print("Grade A")

# elif marks >= 75:
#     print("Grade B")

# elif marks >= 60:
#     print("Grade C")

# elif marks >= 35:
#     print("Grade D")

# else:
#     print("Fail")


#Task10


# quantity = int(input("Enter quantity: "))
# price = float(input("Enter unit price: "))

# if quantity > 0 and price > 0:
#     print("Valid Order")
# else:
#     print("Invalid Order")



#ChallengeTask


name = input("Enter customer name: ")
purchase = float(input("Enter purchase amount: "))
orders = int(input("Enter number of orders: "))

if purchase >= 100000 and orders >= 10:
    segment = "Premium"

elif purchase >= 50000 and orders >= 5:
    segment = "Gold"

elif purchase >= 25000:
    segment = "Silver"

else:
    segment = "Regular"

print("Customer Name:", name)
print("Purchase Amount:", purchase)
print("Number of Orders:", orders)
print("Customer Segment:", segment)



