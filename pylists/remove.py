# to remove specified value

thelist = ["apple","orange","bannana","pineapple"]
thelist.remove("apple")
print(thelist)


# to remove specified using index
thelist = ["apple","orange","bannana","pineapple"]
thelist.pop(3)
print(thelist)


#del function as same as pop

thelist = ["apple","orange","bannana","pineapple"]
del thelist

#clear method is used to delete the content but the list still remains

thelist = ["apple","orange","bannana","pineapple"]
thelist.clear()
print(thelist)

fruits = ["Apple", "Banana", "Orange", "Mango"]
fruits.remove("Banana")
print(fruits)

numbers = [10, 20, 30, 40, 50]
numbers.pop(2)
print(numbers)


colors = ["Red", "Blue", "Green", "Yellow"]
colors.pop()
print(colors)

animals = ["Dog", "Cat", "Lion", "Tiger"]
animals.clear()
print(animals)

marks = [45, 60, 75, 90, 100]
marks.pop(0)
marks.pop(1)
print(marks)