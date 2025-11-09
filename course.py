# print('I love python')
# print('I love programming')

# print('I love python') ; print('I love programming.')



# Dealing with indentation in python
# if True:
#   print('I love programming')
#   print('I love numbers.')
#   if True:
#     print('This is elzero web school')
#     if False:
#       print('This conditions will not be implemented')
#     elif True:
#       print('This condition will be executed')

# This file is created by Mohamed Ahmed Mamdouh Elashmawy


# ----------------------------------------------------------------------------------------------------
# Dealing with data in python
# print(type(100))
# print(type(-50))
# print(type(100.593))
# print(type(-144.03))
# print(type('I love python'))
# print(type('MTI University'))
# print(type([1,2,3,4]))
# print(type((1,2,3,4,'Kamel')))
# print(type({'one':1,'two':2,'three':3}))
# print(2==2)
# print(4==6)
# print(type(4==0))
# print(type(False))



# ----------------------------------------------------------------------------------------------------
# yu cannot include special characters in the variable name
# yu can include numbers only after the first letter of the variable name
# yu can use some naming techniques for the variable naming like camelCase or snake_case
# name = 'Mohamed Ahmed Mamdouh Elashmawy'
# authorName = 'Osama Elzero' # camelCase
# author_course = 'Python programming language' # snake_case

# print(name)
# print(authorName)
# print(author_course)

# print(type(author_course))



# python is a dynamially typed language
# variable = 'Mohamed'
# print(variable)
# variable = 299
# print(variable)
# print(type(variable))

# # get python reserved keywords
# help('keywords')

# import = 5  => syntax error

# print(import)   => syntax error

# assigning multiple variables at the same time
# a,b,c = 1,2,3
# print(a)
# print(b)
# print(c)

# ----------------------------------------------------------------------------------------------------
# here are some errors will happen with this piece of code
# a,b = 1,2,3  => too many values to unpack (expected 2)
# print(a)
# print(b)

# a,b,c = 1,2  => not enough values to unpack (expected 3 got 2)
# print(a)
# print(b)
# print(c)


# ----------------------------------------------------------------------------------------------------
# # \b => backslash
# print('I\b love pyth\bo\bn\b') # love pytn (The last \b in the string is not working)

# # \ => Escape  (new line + backslash)
# print('I \
# love \
# python')

# # A strange syntax but its working
# print('I'' love'' python',)
# print('I','love','python',)
# print('I''love''python')

# # \\ => Escape backslash
# print('I love back slash \\')

# # \' => Escape single quote
# print('I love single quote \'Test\'')

# # \" => Escape double quotes
# print('I love double quotes \"Test\"')

# # \n => Line Feed
# print('This is a \nnew line')

# # \r => Carrige return
# print('ABCDEF\r12345')
# print('ABCDE\r123456')

# # \t => Create a tab
# name = 'Mohamed\tAhmed\tElashmawy'
# print(name)


# ----------------------------------------------------------------------------------------------------
# Concatenation (make a bigger string from some smaller strings)
# first_name = 'Mohamed'
# middle_name = 'Ahmed'
# last_name = 'Elashmawy'

# full_name = first_name + ' ' + middle_name + ' ' + last_name
# print(full_name)


# print(1+1) # 2
# print(f'{1}' + f'{1}') # 11 => This is not the number 11 but concatenating between each '1' string

# # print('number one is ' + 1) # This will produce an error (you can only concatenate strings)
# print('number one is ' + str(1)) # Executed successfully due to converting the number 1 to a string format




# ----------------------------------------------------------------------------------------------------
# # introduction to strings
# myStringOne = 'I love single quote'
# myStringTwo = "I love double quote"

# print(myStringOne)
# print(myStringTwo)

# myStringThree = 'I love double quote "Test"'
# myStringFour = "I love single quote 'Test'"

# print(myStringThree)
# print(myStringFour)

# myStringFive = '''
# First
# second
# third
# '''

# myStringSix = """first
# second \\ 
# third
# """

# print(myStringFive)
# print(myStringSix)



# ----------------------------------------------------------------------------------------------------
# string indexing and slicing

# # indexing
# string = 'I love python'
# print(string[0])  # get the first character
# print(string[2])  # get the third character
# print(string[-1]) # get the first character from the end (the last character)

# # slicing
# # The last index is not included
# print(string[8:11]) # yth
# print(string[3:5]) # ov

# # if the start index is not included, it will begin from the start
# # if the end index is not included, it will print until the end of the string
# print(string[5:]) # e python
# print(string[:11]) # I loe pyth


# # you can not only provide the indexes, you can also add the steps to move with
# print(string[0::1]) # print the full string
# print(string[::1]) # print the full string
# print(string[::2]) # Ilv yhn => print a character then skip the next one until the end of string



# ----------------------------------------------------------------------------------------------------
# # string methods part one
# # len() => get the number of elements in any container
# string = 'I love python'
# print(len(string)) # 13

# # strip, lstrip, rstrip
# string = '        I Love python        '  # new version
# print(len(string))
# print(string.strip()) # delete the leading and trailing whitespaces
# print(string.lstrip()) # delete the leading whitespace only
# print(string.rstrip()) # delete the trailing whitespace only

# string = '"""I love python"""'
# print(string.strip("\""))
# print(string.lstrip("\""))
# print(string.rstrip("\""))

# # title and capitalize
# string = 'i love 2d graphics, 3d technology and python'
# print(string.title()) # capitalize the first character in each word and characters that exist after numbers
# print(string.capitalize()) # capitalize only the first letter of a string

# # zfill
# a,b,c,d,e = '1','11','111','1111', '11111'
# print(a.zfill(4)) # 0001
# print(b.zfill(4)) # 0011
# print(c.zfill(4)) # 0111
# print(d.zfill(4)) # 1111
# print(e.zfill(4)) # 11111

# # upper and lower
# string = string.title()
# print(string)
# print(string.upper())
# print(string.lower())



# ----------------------------------------------------------------------------------------------------
# string methods part 2

# # split, rsplit 
# string = 'I love python and PHP and MySQL'
# print(string)
# print(string.split())
# string = 'I-love-python-and-PHP-and-MySQL'
# print(string.split('-'))
# # The return type is a list
# print(type(string.split('-')))
# print(string.split('-',3))


# # center
# name = 'Mohamed'
# print(len(name))
# print(name.center(20,'-'))


# # count
# string = 'I love python and PHP because PHP and python are easy languages'
# print(string.count('PHP and python',0,9)) # 0
# print(string.count('python')) # 2


# # swapcase
# string = 'I love python'
# string2 = 'I LOVE PYTHON'
# print(string.swapcase())
# print(string2.swapcase())


# startswith, endswith
# full_name = 'Mohamed Ahmed Mamdouh Elashmawy'
# print(full_name)
# print(full_name.startswith('m')) # False
# print(full_name.startswith('M')) # True
# print(full_name.endswith('y')) # True
# print(full_name.endswith('d',8,12)) # False
# print(full_name.endswith('d',8,13)) # True
# print(full_name.startswith('A',9,15)) # False




# ----------------------------------------------------------------------------------------------------
# string methods part 3

# # index
# string = 'I love python'
# print(string.index('p'))
# print(string.index('p',5,13))
# print(string.index('p',1,7))  # ValueError

# # find (same syntax of index function)
# print(string.find('p'))
# print(string.find('p',5,13))
# print(string.find('p',0,7)) # -1 => will not through an error


# # ljust, rjust (left justify, right justify)
# name = 'Mohamed'
# print(name.rjust(10,'$'))  # $$$Mohamed
# print(name.ljust(10,'$'))  #Mohamed$$$



# splitlines
# multiplelines = '''first
# second
# third'''
# print(multiplelines)
# print(multiplelines.splitlines())
# print(type(multiplelines.splitlines()))

# multiplelines = 'first\nsecond\nthird'
# print(multiplelines.splitlines())

# singleline = 'first second third'
# print(singleline.splitlines())



# # expandtabs
# string = 'I\tlove\tpython\tand\tPHP'
# print(string)
# print(string.expandtabs(21))



# # some boolean functions
# string = 'I love python'
# print(string.istitle()) # False
# string = 'I Love Python'
# print(string.istitle()) # True



# # isspace
# space = '    '
# print(space.isspace())

# # islower, isupper
# name = 'Mohamed'
# name = 'MOHAMED'
# name = 'mohamed'
# print(name.islower())  # True
# print(name.isupper())  # False


# # isidentifier
# name = 'Mohamed_Ahmed'
# print(name.isidentifier()) # True
# name = 'MohamedAhmed'
# print(name.isidentifier()) # True
# name = 'Mohamed-Ahmed'
# print(name.isidentifier()) # False
# name = 'MohamedAhmed100100'
# print(name.isidentifier()) # True


# # isalpha, isalnum
# q = 'aabbAABB'
# print(q.isalpha()) # True
# q = '1111222GGGFffJJJj'
# print(q.isalpha()) # False
# print(q.isalnum()) # True





# ----------------------------------------------------------------------------------------------------
# string methods part 4

# # replace (The old string, The new string, number of replacements)
# string = 'I love one two three one one'
# print(string.replace('one','1',1))
# print(string.replace('one','1',2))


# # join
# myList = ['Mohamed','Ahmed','Mamdouh','Elashmawy']
# print(myList)
# print(' '.join(myList))
# print(', '.join(myList))
# print(type(', '.join(myList)))



# ----------------------------------------------------------------------------------------------------
# string formatting (The old way)
# python has a string formatting ways like C Language
# name = 'Mohamed'
# age = 21
# rank = 10
# print('My name is ' + name)
# # print('My name is ' + name + 'My age is ' + age) # TypeError
# # This is the old way
# # %s => string, %d => digit, %f => floating point number
# print('My name is %s'%name)
# print('My name is %s, My age is %d, My rank is %f' %(name,age,rank))

# my_name = 'Mohamed'
# programming_language = 'python'
# experience = 2

# print('My name is %s, I am a %s developer with %d years experience'
#     %(my_name,programming_language,experience))

# my_number = 10
# print('my number is %d'%my_number) # print it as a digit
# print('my number is %f'%my_number) # print it as a floating point number
# print('my number is %.2f'%my_number) # control the number of floating point


# # control number of characters will be displayed on the console
# long_string = 'I love 3d technology and 2d graphics and python and PHP'
# print(long_string)
# print(len(long_string))
# print('%.11s'%long_string)




# ----------------------------------------------------------------------------------------------------
# string formatting (The new way)
# name = 'Mohamed'
# age = 21
# rank = 100

# # here we don't determine the format
# print('My name is {}, My age is {} & Rank is {}'.format(name,age,rank))

# # here we will determine the 
# # {:s} => string, {:d} => digit, {:f} => floating point number, {:.nf} => floating point number with specific number of floating point number
# print('My name is {:s}, My age is {:d} & Rank is {:.2f}'.format(name,age,rank))


# long_string = 'I love 3d technology and 2d graphics and python and PHP'
# print('Message is {:.13s}'.format(long_string))



# Format Money
# This formatting ways is for numbers only
# format specifiers for every 3 digits
# useful for formatting long numbers
# money = 5001456998701269
# print('My money is {:d}'.format(money)) # 5001456998701269
# print('My money is {:_d}'.format(money)) # 5_001_456_998_701_269
# print('My money is {:,.2f}'.format(money)) # 5,001,456,998,701,269

# # Don't think you can put any character (Format Specifier)
# print('My money is {:$d}'.format(money)) # ValueError


# # Determine the pattern of variables it will be displayed
# print('My name is {}, My age is {} & Rank is {}'.format(age,rank,name)) # it will print in the same order or pattern

# # it will print in the pattern I will specify
# print('My name is {2:s}, My age is {0:d} & Rank is {1:f}'.format(age,rank,name))
# # make the 2 variable numbers with floating point number format
# print('My name is {2:s}, My age is {0:.3f} & Rank is {1:.2f}'.format(age,rank,name))


# # Using one of the newest format 3.6+ versions
# print(f'My name is {name}, My age is {age:.2f} & Rank is {rank}')





# ----------------------------------------------------------------------------------------------------
# Introduction to numbers and arithmetics

# integers
# print(type(10))
# print(type(100))
# print(type(-10))
# print(type(-0))
# print(type(-500))
# print() # to print a new line

# # floats
# print(type(100.9))
# print(type(-100.9))
# print(type(500.99))
# print(type(-14.999999999999999999999999999))
# print(type(0.9))
# print()

# # complex numbers
# complex_number = 5+6j
# print(complex_number)  # (5+6j)
# print(type(complex_number))  # <class 'complex'>
# print('Real part is {}'.format(complex_number.real))
# print('Imaginary part is %.0f'%complex_number.imag)
# print(f'Imaginary part is {complex_number.real:.4f}')
# # print('Real part is {:d}'.format(complex_number.real))  # ValueError

# # the only way to print a real or a imaginary part of a complex number by using the old way of string formatting
# print('Real part is %d'%complex_number.real)
# print('Imaginary part is %d'%complex_number.imag)


# you can convert integers and float numbers to a complex one
# but you cannot convert complex numbers to integers or floats

# integer = 5
# floating = 5.70

# print(float(integer))
# print(complex(integer))

# print(int(floating))
# print(complex(floating))

# complexNumber = 5+7j
# print(int(complexNumber))  # TypeError
# print(float(complexNumber))  # TypeError



# print(100/20) # floating point number
# print(int(100/20))

# # exponent
# print(2**5) # 32
# print(5**4) # 625

# # Floor division
# print(15//5)
# print(16//5)



# ----------------------------------------------------------------------------------------------------
# lists part 1 => (append(), extend(), remove(), sort(reverse=True|False), reverse())
# myList = [100,50,-40,14.132,False,'Mohamed','Elashmawy',3+4j]
# print(myList)
# print(myList[0]) # get the first item
# print(myList[-1]) # get the last item
# print(myList[1]) # get the second item


# print(myList[1:5:2])
# myList[0:4] = [40,-15,0.99]
# print(myList)

# myList.append(['Mohamed','Hassan','Wael','Menisy'])
# print(myList)
# print(myList[8][3])

# a = [1,2,3,4]
# b = ['A','B','C']
# c = ['Osama','Elzero','School','Osama','Osama']
# # print(a.extend(b)) # None
# b.extend(c)
# print(b)
# a.extend(b)
# print(a)
# print(len(a))
# a.remove('Osama')
# a.remove('Mohamed') # ValueError
# print(a)
# print(type(a))
# print(f'List a after extendtation is {a}')
# print(f'List b is {b}')
# print(type(f'List a after extendtation is {a}'))
# print(a)

# x = [1,2,3,8,7,0,15,2,8,9,12,17]
# x.sort()
# print(x)
# x.sort(reverse=True)
# print(x)


# a.reverse()
# print(f'list a after reversing is {a}')




# ----------------------------------------------------------------------------------------------------
# Lists part 2 => clear(), copy(), count(), index(), insert(), pop()
# myList = [100,50,-40,14.132,False,'Mohamed','Elashmawy',3+4j]
# print(myList)
# myList2 = myList.copy() # make a shallow copy
# myList.clear()
# print(f'My list is {myList}')  # []
# print(f'My list2 is {myList2}') # [100,50,-40,14.132,False,'Mohamed','Elashmawy',3+4j]

# numbers = [1,2,3,4,5,1,4,5,6,1,3,5,1,1,1,1]
# count = numbers.count(1)
# print(f'Number of 1s in the list is {count}')
# count = numbers.count(4)
# print(f'Number of 1s in the list is {count}')

# names = ['Mohamed','Ahmed','Mahmoud','Shaapan','Elwan','Karim','Hussein']
# print(names.index('Mahmoud'))
# print(names.index('Elwan'))

# print(names)
# names.insert(2,'Mamdouh')
# print(names)
# names.insert(3,'Elashmawy')
# print(names)


# print(names.pop(5)) # provide the index of the element not the element itself
# print(names)

# concatenating strings
# names = names + ['Omar','Makram']
# print(names)
# names.extend(['Omar','Makram'])
# print(names)

# list destruct
# list = [1,2,3,4]
# a,b,_,c = list
# print(a)
# print(b)
# print(c)





# ----------------------------------------------------------------------------------------------------
# Tuples part 1
# tuple1 = ('Mohamed','Ahmed','Mamdouh','Elashmawy')
# print(tuple1)
# print(type(tuple1))

# # you can define tuples with parantheses or without
# tuple2 = 1,2,3,4,5
# print(tuple2)
# print(type(tuple2))
# # you cannot assign or add or delete or edit any item in the tuples
# # tuple1[0] = 'Akram' # TypeError: 'tuple' object does not support item assignment
# print(tuple1[0])
# print(tuple1[-2]) 
# print(tuple1[1:4:2])
# The difference between lists and tuples is you have more dynamic and control on the items in the list
# unlike tuples the items you put in the definition is the only items that will stay in the tuple's structure



# ----------------------------------------------------------------------------------------------------
# Tuples part 2

# we can assign one element only in the tuples

# in this case python will consider it as a string, not a tuple
# first_tuple = ('Osama')
# second_tuple = 'Elzero'

# print(first_tuple)
# print(second_tuple)

# print(type(first_tuple))
# print(type(second_tuple))



# # in this case python will consider it as a tuple, not a string
# first_tuple = ('Osama',)
# second_tuple = 'Elzero',

# print(first_tuple)
# print(second_tuple)

# print(type(first_tuple))
# print(type(second_tuple))


# # concatenating tuples
# third_tuple = first_tuple + second_tuple
# print(third_tuple)
# print(type(third_tuple))
# third_tuple += (1,2,3,True,False,'Mohamed','Elashmawy')
# print(third_tuple)



# string, lists, tuples repeat
# string = 'Mohamed'
# tuple = (1,2)
# list = [1,True]

# print(list * 2)
# print(string * 2)
# print(tuple * 2)


# Tuple destruct
# tuple = ('a','b','c','d')
# a,b,_,c = tuple
# print(a)
# print(b)
# print(c)


# print(len(tuple))
# print(type(tuple))
# print('count of letter a in the tuple = {:d}'.format(tuple.count('a'))) # 1
# print('index of letter d in the tuple = {:d}'.format(tuple.index('d'))) # 3




# ----------------------------------------------------------------------------------------------------
# sets => introduction

# set is not ordered and not indexed
# my_set = {'Mohamed','Ahmed','Mamdouh','Elashmawy'}
# print(type(my_set))
# print(len(my_set))
# print(my_set)

# # print(my_set[1])  # TypeError: 'set' object is not subscriptable
# my_tuple = (1,2,3,4,5)

# # This process is usual with lists and tuples
# print(my_tuple[1:4]) # Escape the 4th index

# # This process is unusual with sets and will produce errors due to sets is not indexed
# # print(my_set[1:4]) # TypeError: 'set' object is not subscriptable


# # the sets items are unique
# my_set2 = {'Mohamed','Ahmed','Mamdouh','Elashmawy','Mohamed','Elashmawy'}
# print('my_set2 = {}'.format(my_set2))


# # you can only use numbers, strings, Boolean and Tuples in the sets items because they are immutable types
# my_set3 = [1,2.554,'Mohamed',False,(6,7,8,9)]
# print(my_set3)

# # sets concatenation
# my_set3 += {(10,11,12,13)} # successfully done because tuples are one of the hashable types

# # my_set3 += {[1,2,3,4]} # TypeError: unhashable type 'list'
# print(my_set3)




# ----------------------------------------------------------------------------------------------------
# sets => Methods part 1
# clear(), add(), remove(), pop(), union(), update(), discard(), copy()

# clear()
# a = {1,2,3,4}
# print(a)
# a.clear()
# print(f'the set after clearing: {a}')


# union()
# a = {1,2,3,4}
# b = {'Mohamed','Ahmed','Mamdouh','Elashmawy'}
# print(a | b) # a way to union the sets
# print(a.union(b))
# print(b.union(a))
# c = {True,False}
# print(a.union(b,c))
# print(b.union(a,c))
# print(c.union(a,b))

# print(a | b | c) # union the three methods
# print(a)

# add()
# print(a) # {1,2,3,4}
# a.add(5) # add an item to the set 'a'
# print(a) # {1,2,3,4,5}


# copy() => shallow copy
# d = a.copy() # return a shallow copy of the set 'a'
# print(a)
# print(d)
# a.add(6) # The impact happened in the original set not reflected on the copy set
# print(a)
# print(d)


# remove()
# b.remove('Elashmawy')
# print(b)
# b.remove('Elashmawy') # KeyError: 'Elashmawy'



# discard()
# q = {True,False}
# print(q)
# q.discard(False)
# print(q)
# q.discard(False)
# print(q)
# The difference between discard and remove is discard don't produce an error if it doesn't find
# the argument in the set, unless remove produce a KeyError if it doesn't find the argument
# provided in the list


# pop() => you don't specify the index, python will delete an item randomly from the set
# a = {1,2,3,4}
# print(a.pop())
# print(a.pop())
# print(a)


# update() => you can update with a union itself or with another types like lists or tuples
# k = {1,2,3,4}
# print(k)
# k.update([6,7,8,10,65]) # update with a list
# print(k)
# k.update(('Mohamed','Elashmawy'))
# print(k)
