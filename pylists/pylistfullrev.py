fruits = ["apple","orangfe","mago"]
print(fruits)


my_details = ["naveen",21,"rathinam","bca"]
print(my_details)



# accessing items

fruits = ["Apple", "Banana", "Orange", "Mango"]
print(fruits[0])
print(fruits[1])


# negative  indexing 

its = ["Apple", "Banana", "Orange", "Mango"]
print(its[-1])



numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])

if 60  in numbers:
     print("yes it is")




#changing the list



fruits = ["Apple", "Banana", "Orange"]
fruits[2]  = "grapes"
print(fruits)

fruits = ["Apple", "Banana", "Orange"]
fruits[1:2] = ["mango","grapes"]
print(fruits)

numbers = [10, 20, 30, 40, 50]
numbers[1] = 100
print(numbers)


cars = ["BMW", "Audi", "Benz", "Toyota"]
cars[1] = "Honda"
cars[3] = "Tesla"
print(cars)


marks = [50, 60, 70, 80, 90]
marks[1:3]=[100,200]
print(marks)

languages = ["Python", "Java", "C++"]
languages[1:2] = ["html","css"]
print(languages)



#practise 
number = [10,20,30,40,50]
number[1]=100
number[3]=200
print(number)
number [1:3] = [300,400]
print(number)






#lists practise test

students = ["Arun", "Ravi", "Kumar", "Vijay"]
print(students[1])
print(students[-1])
print(students[1:4])
print("----------------------------------")




marks = [45, 60, 70, 80, 90]
marks[1] = 65
marks[4]  = 100
print(marks)



languages = ["Python", "Java", "C++"]
languages.append("javascript")
languages.insert(1,"HTML")
languages.append("css")
languages.append("sql")
print(languages)

# Python Lists - Practice 01

# Q1: Create a list
fruits = ["Apple", "Banana", "Orange"]
print("Fruits:", fruits)

# Q2: Access list items
numbers = [10, 20, 30, 40, 50, 60]
print("Positive indexing:", numbers[2])
print("Negative indexing:", numbers[-1])

# Q3: Slicing
print("Slicing:", numbers[1:4])

# Q4: Change list items
marks = [45, 55, 65, 75, 85]
marks[1] = 100
marks[4] = 95
print("Updated marks:", marks)

# Q5: Add items
cars = ["BMW", "Audi", "Benz"]
cars.append("Toyota")
cars.insert(1, "Honda")
print("Updated cars:", cars)

# Q6: Extend a list
languages = ["Python", "Java"]
languages.append("HTML")
languages.append("CSS")

new_languages = ["C", "C++"]
languages.extend(new_languages)

print("Languages:", languages)




fruits = ["Apple", "Mango", "Orange"]
print(fruits)



student = ["name",22,87,True]
print(student)



numbers = [10, 20, 30, 40, 50, 60]
print(numbers[0])
print(numbers[-1])
print(numbers[1:4])
if 50 in numbers:
  print(numbers)
else:
  print("no")


cars = ["BMW", "Audi", "Toyota", "Benz"]
cars[1] = "Honda"
cars[2:4] = ["Tata","Mahindra"]
print(cars)


languages = ["HTML", "CSS"]
languages.append("Javascript")

languages.insert(1,"Python")
print(languages)
extralanguages=["Java","C++"]
languages.extend(extralanguages)
print(languages)


mobiles = ["Samsung", "iPhone", "Redmi", "OnePlus"]
print(mobiles)
mobiles = ["Samsung", "iPhone", "Redmi", "OnePlus"]
mobiles.remove("Redmi")
print(mobiles)


mobiles = ["Samsung", "iPhone", "Redmi", "OnePlus"]
mobiles.pop(1)

print(mobiles)



mobiles = ["Samsung", "iPhone", "Redmi", "OnePlus"]
del mobiles[0]
print(mobiles)

mobiles = ["Samsung", "iPhone", "Redmi", "OnePlus"]
mobiles.clear()
print(mobiles)





fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]
fruits[1:3] = ["Watermelon","Kiwi"]
print(fruits)



fruits = ["Apple", "Banana", "Orange", "Mango"]
fruits.remove("Banana")
print(fruits)





fruits = ["Apple", "Banana", "Orange", "Mango"]

fruits.pop(2)
print(fruits)




fruits = [1,2,3,4,5]

del fruits

movies = ["asuran","viduthalai","vadachennai","arasan"]
movies.clear()
print(movies)









fruits = ["Apple", "Banana", "Orange"]
fruits.remove("Orange")
print(fruits)

cars = ["BMW", "Audi", "Toyota", "Benz"]
cars.pop(1)
print(cars)




numbers = [45, 12, 89, 23, 5]
numbers.sort(reverse = True)
print(numbers)

numbers = [45, 12, 89, 23, 5]
numbers.sort()
print(numbers)


numbers = [45, 12, 89, 23, 5]
numbers.reverse()
print(numbers)


shopping = ["Milk", "Eggs", "Rice"]
brother = shopping.copy()
brother.append("Chicken")
print(brother)



fruits = ["Apple", "Mango", "Orange"]
new_fruits = fruits.copy()
print(fruits)
print(fruits)



vegetables = ["Carrot", "Tomato", "Onion"]
newveg = vegetables.copy()

newveg.append("pinapple")
print(newveg)
fruits = ["apple","banana","orange"]
print(fruits[1])


fruits[2]  = "mango"
print(fruits)
fruits.append("grapes")
print(fruits)

fruits.remove("banana")
print(fruits)
numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])
nums = [45, 10, 30, 5, 20]
nums.sort()
print(nums)

nums = [12, 50, 25, 80, 40]
nums.sort(reverse=True)
print(nums)

colors = ["Red", "Blue", "Green"]
colors.copy()
print(colors)
newcolor = colors.copy()
print(newcolor)
newcolor.append("yellow")
print(newcolor)



list1 = ["Apple", "Banana"]
list2 = ["Orange", "Mango"]
result = list1+list2
print(result)


list1.append(list2)
print(list1)


a = [10, 20]
b = a.copy()
b.append(30)

print(a)
print(b)