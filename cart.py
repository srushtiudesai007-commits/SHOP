items=["shoes","clothes","smartphone","smartwatch", "bluetooth speaker"]
prices=[]

for item in items: 
  price=float(input(f"Enter price for {item}: "))
  prices.append(price)

total=sum (price)

print("\n purchase summary")
for item , price in zip (items,prices):
  print(f"{item}: Rs. {price} ")

print("Total purchase amount :Rs.",total)
