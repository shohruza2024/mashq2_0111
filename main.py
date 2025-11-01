#1-misol
my_tuple = (12, 56, 78, 17, 89, 23)
print(f"Berilgan tuple: {my_tuple}")

my_list = list(my_tuple)
reverse_list = (my_list[::-1])

print(tuple(reverse_list))

#2-misol
my_tuple = (12, 45, 67, 12, 20)
print(f"Tuple: {my_tuple}")

minmum_num = max(my_tuple)
print(f"Eng kichik element: {minmum_num}")

#3-misol
my_tuple = (20, 45, 60, 89, 23, 10, 22)
print(f"Tuple: {my_tuple}")

odd_num = tuple(filter(lambda x: x % 2 != 0, my_tuple))
print(f"Tuple'dagi toq sonlar: {odd_num}")

4-misol
numbers = (1, 2, 3, 4, 5, 6)
print(f"Berilgan tuple: {numbers}")

result = map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers))

print(tuple(result))


#5-misol
my_tuple = (20, 45, 60, 89, 23, 10, 22)
print(f"Tuple: {my_tuple}")

kopaytirish = tuple(map(lambda x: x * 3, my_tuple))
print(f"Elementlar: {kopaytirish}")
