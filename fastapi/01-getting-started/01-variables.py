"""
    Variables - Numbers
    You have $50. You buy an item that is $15 with a tax of 3%. 
    Print how much money you have left.
"""

money = 50
item_price = 15
tax_rate =  .03
tax = item_price * tax_rate
total_cost = item_price + tax
balance = money - total_cost

print(f"Total balance amount is {balance}")