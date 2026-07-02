###   PROJECT 2: STOCK PORTFOLIO TRACKER   ###

stock = {
    "Tesla": 160000,
    "NVIDIA": 760000,
    "Apple": 180000,
    "Google": 140000,
    "Microsoft": 230000,
    "Samsung": 260000
}

total = 0

file = open("portfolio.txt", "w")
file.write(f"{"=" * 10} STOCK PORTFOLIO TRACKER {"=" * 10}\n\n")
file.write("Stocks List:\n")


print(">> How many different Stocks do you own?")
num = int(input(">> Enter amount of Stocks: "))

for i in range(num):

    name = input("\nEnter Stock Name: ")
    quantity = int(input("Enter Quantity: "))

    if name in stock:

        investment = stock[name] * quantity
        total += investment

        print(name, ":", quantity, "x", stock[name], "= $", investment)

        file.write(name + " : " + str(quantity) + " x " + str(stock[name]) +
                   " = $" + str(investment) + "\n")

    else:

        print("Stock not Found!")
        file.write(name + " : Stock not Found!\n")

print("\nTotal Investment = $", total)

file.write("\nTotal Investment = $" + str(total) + "\n")
file.write("=" * 45)

file.close()

print("\nPortfolio saved to portfolio.txt")
