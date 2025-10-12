"""

print ("hello")
#variables declaration

x = 10                              # integer
print (x, "=>",  type(x))
y = 20.10                           # float
print (y, "=>",  type(y))
z="Hello"                           # string
print (z, "=>", type(z))
arr = [1,2,3]                       # list
print (arr, "=>", type(arr))

arr1=[1,2.5,'Hello', "A"]           # list with multiple datatypes
print (arr1[1], "=>", type(arr1))

ed={'name':"John", 'age':30}        # dictionary
print (ed['name'], "=>", type(ed))

a=True
print (a, "=>", type(a))             # boolean
"""


#--------------------------------------------String---------------------------------------------------
"""
s="Hello World"
print (s)
print (s[0])                          # first character



print (s[2:5])                        # substring
print (s[6:])                         # substring from 6th character to end
print (s[-1])                         # last character
print (s[-5:])                        # last 5 characters
print (s*2)                           # string repetition



print (s + " TEST")                    # string concatenation
print (len(s))                        # length of string
print(s.lower())                       # convert to lowercase
print(s.upper())                       # convert to uppercase
print(s.replace("H", "J"))            # replace character


print("Where do you live?")
location = input()
print("So you live in " + location)


"""
"""
s = str(55)
print(s, "=>", type(s))
k=int(s)
print(k, "=>", type(k))
f=float(s)
print(f, "=>", type(f))

"""
"""


favourite_number = ['hello', 'hi', 'hey', 'hola', 'bonjour']
for word in favourite_number:
    if word == 'hey':
        print('I found it!')
        continue
    else:
        print('Not found')
print(word)

"""

"""
arr=[5,4,3,2,1]
for i in range(5):
    for j in range(5):
        print(j, end=' ')

    print("\n")

"""


globalv = 30
def f1unc():
    li = 20

    def myfunc():
        localv = 20
        print ("local variable:", localv)
        print ("global variable:", globalv)
        print ("enclose_V:", li)
    myfunc()

f1unc() 



