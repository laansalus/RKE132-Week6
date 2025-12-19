import random


""" item1 = "apples"
item2 = "bread"
item3 = "milk"
item4 = "eggs" """

shopping_list = ["apples", "bread", "cheese", "milk", "eggs", "butter", "cheese"]

""" print(shopping_list[1])
shopping_list[1] = "bananas"
 """

""" for item in shopping_list[4]:
    print(item) """

""" print(shopping_list) """
#len
print(f"We have {len(shopping_list)} items on the list.")

#uue elemendi lisamine nimekirja
#append()
""" shopping_list.append("cheese")
 """

#mitme elemendi lisamine nimekirja
#extend()

shopping_list.extend(["flour", "soda", "baking powder"])

#eemaldab esimese nimetatud elemendi
#remove()
shopping_list.remove("cheese")

for item in shopping_list.copy():
    if item == "cheese":
        shopping_list.remove(item)

#duplikaatide loendamine
n = shopping_list.count("cheese")

print(f"There are {n} cheese items on the list.")


print(f"We have {len(shopping_list)} items on the list.")

#asendamine
#index()
""" apple_index = shopping_list.index("apples")
shopping_list[apple_index] = "bananas """"

#otsing loendis
found = False

""" for item in shopping_list:
    if item == "milk":
        found = True
        break """

found = "milk" in shopping_list


if found:
    print("Milk is already on the list.")
else:
    print("There is no milk on the list.")


print(f"You can find apples at {apple_index}")


print(shopping_list)

for item in shopping_list:
    print(item)

#sort()
""" shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "eggs", "cheese"]
print(shopping_list)
shopping_list.sort(reverse=True)
print(shopping_list) """

#reverse()
shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "eggs", "cheese"]
print(shopping_list)
shopping_list.reverse()
print(shopping_list)

#random()
shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "eggs", "cheese"]
random_item = random.choice(shopping_list)
print(random_item)
