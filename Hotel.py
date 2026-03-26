cost_per_day = 150000

days = int(input("Enter the number of days you will stay: "))
total_cost = cost_per_day * days

if days >= 3 and days <= 5:
    Discounted_price = days * cost_per_day * 0.8
    print(Discounted_price)

elif days >= 6 and days >= 9:
    Discounted_price = days * cost_per_day * 0.75
    print(Discounted_price)

else:
    print("No Discount")