#input list1 = ["Rohit", 18, "KR Mangalam University"]
#output: ["KR Mangalam University", 18, "Rohit"]
#input list2 = [2]
#output: [2]

#marks = [90, 98, 55, 20, 33, 58, 100]
#above_75 = [90, 98, 100] 
#below_40 = [55, 20,33, 58]



# list = []

# for i in range(5):
#     list1 = int(input("enter numbers:"))
#     list.append(list1)

# print(list[::-1])


# marks = [90, 98, 55, 20, 33, 58, 100]
# above = 0
# below = 0 
# for i in marks:
#     if(i > 75):
#         above += 1
#     elif(i < 40):
#         below += 1
# print(above, below, sep=" ")

# list = [30, 40, 65, 90]

# i = 0
# above = 0
# below = 0
# while i < len(list):
#     if(list[i] > 75):
#         above += 1
#     elif(list[i] < 40):
#         below += 1
#     i += 1
# print(above, below, sep=" ")


# list = [1, 3, 4, -2, -9, 7, -3, 6]
# positive = 0
# negative = 0
# for i in list:
#     if(i > 0):
#         positive += 1
#     elif(i < 0):
#         negative += 1
# print(positive, negative, sep=" ")







# count the numbers of digits of a number

# num = 12345
# count = 0

# while num > 0:
#     num = num // 10
#     count += 1

# print(count)


#count the numbers of digits of a number

# number = 123456789
# count = 0

# while number > 0:
#     number = number // 10
#     count = count + 1

# print(count)


# Reverse a number

# num = 1234
# number = 0

# while num > 0:
#     digit = num % 10

#     number = number*10 + digit

#     num = num // 10

# print(number)


# n = int(input('enter a number: '))
# rev = 0
# sign = 1

# if(n < 0):
#     sign = -1

#     n = n * -1     #n = abs(n)

# while n > 0:

#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n // 10

# print(rev * sign)






# check if a number is palindromic or not

# num = 12321
# original = num
# rev = 0

# while num > 0:
#     digit = num % 10

#     rev = rev*10 + digit

#     num = num // 10

# print(rev)

# if rev == original:
#     print('Number is Palindrome')
# else :
#     print('Number is not Palindrome')
  


# Check if the given number is Armstrong Number

# num = 370
# original = num
# temp = num
# sum = 0
# count = 0

# while original > 0:
#     original = original // 10
#     count += 1

# print(count)


# while temp > 0:
#     digit = temp % 10

#     sum = sum + digit**count

#     temp = temp // 10

# print(sum)


# if sum == num:
#     print('Given number is a Armstrong number')
# else :
#     print('Given number is not a Armstrong number')


#convert decimal to binary (1017) 1100

# binary = " "
# n = 12

# while n>0:
#     bit = n % 2

#     binary = str(bit) + binary
#     n = n//2

# print(binary)

#convert binary to decimal

# binary = 1011

# decimal = 0

# pow = 0

# while binary > 0:
#     bit = binary % 10
#     decimal += (bit) * 2**pow
#     binary = binary // 10
#     pow += 1

# print(decimal)


#count number of digits of a given number

# n = int(input("Enter a numbers: "))
# count = 0

# while n > 0:
#     n = n // 10
#     count += 1

# print(count)

#reverse a number

# n = int(input("Enter a number: "))

# rev = 0
# original = n

# while n > 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n // 10

# print(rev)

#reverse a number for both positive and negative value
# n = int(input("Enter a number: "))

# rev = 0
# original = n
# sign = 1

# if n < 0:
#     sign = -1
#     n = n * -1

# while n > 0:
#     digit = n % 10

#     rev = rev * 10 + digit

#     n = n // 10

# print(rev * sign)    #we can check the maxLimit and minLimit if constraints are given


#Check if a number is a Palindrome

# n = int(input("Enter a number: "))
# rev = 0
# original = n

# if n < 0:
#     print("False")

# while n > 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n // 10

# if rev == original:
#     print("True")
# else:
#     print("False")


#Check if a given number is armstrong or not

# n = int(input("Enter a number: "))
# count = 0
# temp = n
# original = n

# while n > 0:
#     n = n // 10
#     count += 1

# print(count)

# while temp > 0:
#     digit = temp % 10
#     sum = sum + digit**count
#     temp = temp // 10

# print(sum)

# if sum == original:
#     print("Given Number is a Armstrong Number")
# else:
#     print("Given Number is Not a Armstrong Number")
















# import array as arr

# arrName = arr.array('i', [12, 6, 8, 9, 5])
# print(arrName)

#operation

# 1. Add
# a. Append() creates new array of origanal's double array and copy original array (every time twice new array when array space completes), space available O(1), if space not available O(n)

# arrName.append(10) -->space O(n)
# print(arrName)
# arrName.insert(0, -9)
# print(arrName)

# b. Insert
# insert(index, value) (when value insert in mid of the array O(n), when insert at the last, time complexity O(1))

# 2. Delete 
# a. remove() value search and then delete 
# b. pop() or pop(index) delete 2 ways paramete wali O(n), and if without paramete wali the delete last wali O(1) 

# arrName.remove(12)  #-->> when remove from 1 st and mid position O(n), when we remove from last position O(1) shifting karni padti h
# print(arrName)


# arrName.pop(1)

# print(arrName)

# arrName[0] = 40   #--> values update and access

# print(arrName)





# import array as arr

# arrName = arr.array('i', [12, 6, 8, 9, 5])
# print(arrName)


# for i in range(0, len(arrName)):
#     print(arrName[i], end=' ')


# for i in range(0, len(arrName), 2):   #alternative value print
#     print(arrName[i], end=' ')




# count ooccurance of a given element in a given array
# import array as arr
# arrName = arr.array('i', [14, 17, 8, 14, 9, 43])
# target = 14
# count = 0

# for i in range(0, len(arrName), 1):
#     if arrName[i] == target:
#         count += 1

# print(count)



# check if an array is sorted forwad, backward, or not at all


# import array as arr

# arrName = arr.array('i', [9, 8, 11, 10, 5, 4])
# increasing = True
# decresing = True

# for i in range(len(arrName)-1):
#     if arrName[i] > arrName[i+1]:
#         increasing = False
#     if arrName[i] < arrName[i+1]:
#         decreasing = False

# if decreasing == True:
#     print('Array is Decreasing')

# elif increasing == True:
#     print('Array is Increasing')

# else :
#     print("NOT at all array")


#Print Alternate elements of an array

# import array as arr

# arrName = arr.array('i', [2, 6, 9, 11, 28, 53])

# n = 0
# while len(arrName) > n:
#     print(arrName[n])
#     n += 2
    
# for i in range(0, len(arrName), 2):
#     print(arrName[i])

#Calculate Sum and Product of Array Elements

# import array as arr

# arrName = arr.array('i', [3, 6, 4, 3, 9, 3, 2, 4, 8, 1])

# sum = 0
# product = 1

# for val in arrName:
#     sum += val
#     product *= val

# print(sum)
# print(product)

# Count occurance of a target number in an array
# import array as arr

# arrName = arr.array('i', [2, 4, 6, 8, 1, 3, 5, 7, 9])
# target = 5
# count = 0
# n = 0
# while n < len(arrName):      #can use for loop as well
#     if arrName[n] == target:
#         count += 1
#     n += 1

# print(count)


#check if an array is sorted forward, backward, or not at all

# import array as arr

# arrName = arr.array('i', [9, 8, 10, 6, 5])

# inc_sort = True
# dec_sort = True
# i = 0
# for i in range(0, len(arrName)-1):
#     if arrName[i] < arrName[i+1]:
#         dec_sort = False
#     if arrName[i] > arrName[i+1]:
#         inc_sort = False

# if inc_sort == True:
#     print('Array is sorted forward')
# elif dec_sort == True:
#     print('Array is sorted backward')
# else :
#     print('Array is neither sorted forward nor backward')


#count unique and duplicat elements in an array 

# import array as arr

# arrName = arr.array('i', [1, 6, 3, 8, 9, 3, 54, 7, 5, 2, 8, 9])

# unique = 0
# duplicate = 0
# Method 1
# dict = {}

# for num in arrName:
#     if num in dict:
#         dict[num] += 1
#     else:
#         dict[num] = 1


# for count in dict.values():
#     if count == 1:
#         unique += 1
#     else:
#         duplicate += 1

# print("Duplicate elements count:", duplicate)
# print("Unique elements count:", unique)


# Method 2
# arrName = arr.array('i', sorted(arrName))


# i = 0
# while i < len(arrName):
#     count = 1
#     while i + 1 < len(arrName) and arrName[i] == arrName[i + 1]:
#         count += 1
#         i += 1

#     if count == 1:
#         unique += 1
#     else:
#         duplicate += 1

#     i += 1

# print("Duplicate elements count:", duplicate)
# print("Unique elements count:", unique)


#Check if two elements exist with a sum equal to a target value

# import array as arr

# arrName = arr.array('i', [2, 4, 6, 3, 8, 3, 9, 1, 0, 6])

# target = 17
# ele_exist = False
# arrName = arr.array('i', sorted(arrName))

# for i in range(0, len(arrName)-1):
#     sum = arrName[i] + arrName[i+1]

#     if sum == target:
#         ele_exist = True
#     else :
#         ele_exist = False

# if ele_exist == True:
#     print('There exists such elements')
# elif ele_exist == False:
#     print('No such element exists')


#Find the minimum element in an array

# import array as arr

# arrName = arr.array('i', [2, 4, 6, 8, 6 , 5, 2, 1, 6, 4, 3, -4])

# #method 1 sort the array and return the index 0 element or

# minimum = float('inf')

# for val in arrName:
#     minimum = min(minimum, val)

# print(minimum) 


#find the second minimum element; if none, print -1

# import array as arr

# arrName = arr.array('i', [2, 5, -3, 6, 8, -1, 4, 9, 7, -9])

#method 1 is to sort the given array and return the index 1 or

# minimum = float('inf')
# s_min = float('inf')


# if len(arrName) < 2:
#     print(-1)
    
# for val in arrName:
#     if val < minimum:
#         s_min = minimum
#         minimum = val
#     elif minimum < val < s_min:
#         s_min = val

# if s_min == float('inf'):
#     print(-1)
# else:
#     print(s_min)





#Sum of max and min

# import array as arr

# arrName = arr.array('i', [2, 4, 7, -5, 4, -4, 5, -2, 5, 7, 9])

# minimum = float('inf')
# maximum = float('-inf')
# for val in arrName:
#     minimum = min(minimum, val)
#     maximum = max(maximum, val)
# print(maximum + minimum)




#Duplicate in array

# import array as arr

# arrName = arr.array('i', [9, 5, 4, 7, 7, 2, 1, 7, 6, 8])
# arrName = arr.array('i', sorted(arrName))

# count = 0
# i = 0

# while i < len(arrName) - 1:
#     if arrName[i] == arrName[i + 1]:
#         count += 1

#         while i < len(arrName) - 1 and arrName[i] == arrName[i + 1]:
#             i += 1
#     i += 1

# print(arrName)
# print(count)




#find the missing number in an array 268, second max, max value


# import array as arr
# arrName = arr.array('i', [1, 3 , 4, 5, 6, 38, 68, 86, 9])

# firstMax = float('-inf')   -math.inf
# secMax = float('-inf')   -math.inf


# for val in arrName:
#     if firstMax < val:
#         secMax = firstMax
#         firstMax = val

#     elif secMax < val and val != firstMax:
#         secMax = val

# print(secMax)






# import array as arr

# arrName = arr.array('i', [1, 4, 3, 8, 9, 2, 4, 8, 4])
# n = len(arrName)

# for i in range(0, n):
#     if arrName[i] > arrName[i+1] and arrName[i] > arrName[i-1]:
#         arrName[i] = arrName[i+1]
#         arrName[i+1] = arrName[i+2]
#         arrName[i-1] = arrName[i]

# print(arrName)






# arr = [2, 5, 3, 7, 5, 9]
# n = len(arr)

# for i in range(1, n - 1):
#     if arr[i] > arr[i + 1] and arr[i] > arr[i - 1]:
#         arr[i] = arr[i + 1]
#         arr[i + 1] = arr[i]
# isSorted = True
# for i in range(n - 1):
#     if arr[i] > arr[i + 1]:
#         isSorted = False
#         break

# print(arr)
# print(isSorted)



#find max and second max from a given array

import array as arr

arrName = arr.array("i", [2, 3, 5, 7, 4, 8, 65, 3, 4, 78, 34, 676, 9,865])

firstMax = float('-inf')
secondMax = float('-inf')

for val in arrName:
    if firstMax < val:
        secondMax = firstMax
        firstMax = val

    if firstMax < val < secondMax:
        secondMax = val

print(firstMax)
print(secondMax)