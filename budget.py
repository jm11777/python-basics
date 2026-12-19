#Create a program where you are going to have a nested list containing the item name and item price in the sublist. There should be at least 10 items. Your program should display the names of items that are within the customer’s budget. For example, your list= list=[['banana',1],['chips', 3]……]. Take budget as input.
food=[['banana',0.75], ['apple',0.55], ['chips',2.5], ['milk',3], ['bread', 2.5], ['chicken', 25], ['fish',30], ['strawberry',2.25], ['tomato', 1], ['lettuce',3], ['cucumber',1.75]]
budget=int(input('What is your budget:'))
for i in range(11):
    if food[i][1]<budget:
        a=int(budget//food[i][1])
        print(a,' ',food[i][0])
