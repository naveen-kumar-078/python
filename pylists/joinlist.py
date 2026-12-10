list1 = ["apple","orange","banna"]
list2 = [1,2,3]
list3 = list1+list2
print(list3)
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