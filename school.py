items = ['pencil','eraser','notebook','sharpner','glue']
stock_count=[12,0,8,5,3]
intvent={item: count for item, count in zip(items,stock_count)}
print('Full inventory',intvent)
in_stock_items = [item for item in items if intvent[item]>0]
print("Items in stock",in_stock_items)
chosen_item = input("Which item do you want to buy")
if chosen_item not in intvent or intvent[chosen_item]==0:
    print(chosen_item,'is out of stock! Stopping the checker')
    exit()
price=[10,5,40,15,20]
markup = int(input('Enter markup price for each item: '))
marked_up_price=list(map(lambda p: p + markup,price ))
print('Marked up prices',marked_up_price)
item_index = items.index(chosen_item)
chosen_price = marked_up_price[item_index]
print(f"Price of{chosen_item} after markup{chosen_price}")
intvent[chosen_item]=intvent[chosen_item]-1
print(chosen_item,"purchased!Remaining stock:",intvent[chosen_item])
print("")
print("==== School store inventory checker ====")
print("Items bought",chosen_item)
print("price paid",chosen_price)
print("Updated inventory",intvent)
print("========================================")