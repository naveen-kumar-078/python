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
