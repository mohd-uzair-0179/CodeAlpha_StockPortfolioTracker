###   PROJECT 2: STOCK PORTFOLIO TRACKER   ###

stock = {
    "Tesla": 160,
    "NVIDIA": 760,
    "Apple": 180,
    "Google": 140,
    "Microsoft": 230
}

total = 0

file = open("portfolio.txt", "w")

print(">> How many different Stocks do you own?")
num = int(input(">> Enter Stocks: "))

for i in range(num):

    name = input("\nEnter Stock Name: ")
    quantity = int(input("Enter Quantity: "))

    if name in stock:

        investment = stock[name] * quantity
        total += investment

        print(name, ":", quantity, "Shares =", investment)

        file.write(name + " : " + str(quantity) + " Shares = " + str(investment) + "\n")

    else:

        print("Stock not Found!")
        file.write(name + " : Stock not found!\n")

print("\nTotal Investment =", total)

file.write("\nTotal Investment = " + str(total))

file.close()

print("Portfolio saved to portfolio.txt")
