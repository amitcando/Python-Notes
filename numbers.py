# Int, or integer, is a whole number, positive or negative, without decimals, of unlimited length.
# Float, or "floating point number" is a number, positive or negative, containing one or more decimals.
# Float can also be scientific numbers with an "e" to indicate the power of 10.
# Complex numbers are written with a "j" as the imaginary part


number_of_black_tea = 10
number_of_green_tea = 12

total_tea = number_of_black_tea + number_of_green_tea

# Here we can print same things in different syntax
print(f"Total number of cup of Tea : {total_tea}")
print("Total number of cup of Tea : ",total_tea)

# Addition
add = 3+1
print("Add : ",add)

# Substraction
sub = 3-1
print("Sub : ",sub)

# % used to find remender or we can say leftover
modules = 5%2           
print("Reminder : ",modules)

# Here you get decimal value 2.5
division = 5/2          
print("Division for float value : ",division)

# Here you get integer value 2
division_second = 5//2      
print("Division for integer value : ",division_second)

# Single * used for multiplication
multiply = 2*3              
print("Multiplay : ",multiply)

# Double ** used for squar
squar = 2**3                
print("Square value : ",squar)

# type() function used to check type of any object 
print("Check type of any object : ",type(division))          
print("Check type of any object : ",type(division_second))

# Boolean data type
am_i_man = True
print("Am I man : ",am_i_man)
print(type(am_i_man))

# Boolean upcasting
my_age = 23 + am_i_man          # Here added 1 in 23 because am_i_man is true and true represent 1
print("My age : ",my_age)

# Print integer in boolean format
i_have_no_egg = 0               # Print false only for 0, None , and some other limited words
print(bool(i_have_no_egg))

i_have_one_egg = 1
print(bool(i_have_one_egg))     # Print true for almost all words except 0, None, and some other words

# String
my_name_start_with = 'A'
print("My name start with : ",my_name_start_with)
print(type(my_name_start_with))

my_name_start_with = 'B'
print("My name start with : ",my_name_start_with)
print(type(my_name_start_with))

# Floating point
value_of_pi = 3.14              # decimal also exist we need to improt from decimal package if we need long value after decimal(.)
print("Value of Pi : ",value_of_pi)
print(type(value_of_pi))

# Complex number
com = 5j
com_1 = 3 + 4j
com_2 = -6j
print("Complex number : ",com,com_1,com_2)
print(type(com),type(com_1),type(com_2))

# type conversion
x = 1    # int
y = 2.8  # float
z = 1j   # complex

#convert from int to float using float() function:
a = float(x)

#convert from float to int using int() function:
b = int(y)

#convert from int to complex using complex() function:
c = complex(x)

#convert from int to string using str() function:
d = str(x)

print(a)
print(b)
print(c)
print(d)

print(type(a))
print(type(b))
print(type(c))
print(type(d))


# Specify a Variable Type
# int() - constructs an integer number from an integer literal, a float literal (by removing all decimals), or a string literal (providing the string represents a whole number)

x = int(1)   # x will be 1
y = int(2.8) # y will be 2
z = int("3") # z will be 3

# float() - constructs a float number from an integer literal, a float literal or a string literal (providing the string represents a float or an integer)

x = float(1)     # x will be 1.0
y = float(2.8)   # y will be 2.8
z = float("3")   # z will be 3.0
w = float("4.2") # w will be 4.2

# str() - constructs a string from a wide variety of data types, including strings, integer literals and float literals

x = str("s1") # x will be 's1'
y = str(2)    # y will be '2'
z = str(3.0)  # z will be '3.0'
