# EXERCISE 1 
# Write program that check if a number is even or odd 
name=str(input("ENTER YOUR NAME"))
print ("YOU ARE WELL COME",name)
num=int(input("PLEASE ENTER THE NUMBER"))
if num %2==0:
    print(name,"THE NUMBER IS EVEN")
else:
    print(name,"THE NUMBER IS ODD")
#EXECERCISE 2
# use a for loop to print number 1 to 10
print("SO",name,"LET US PRINT FROM  NUMBER 1 TO 10")
number=(1,10)
for number in range (1,11):
    print(number)
# EXECERCISE3
# use a while loop to print "hello" 5 times
word=1
while word<=5:
    print("hello")
    word +=1
    
print("THANK YOU",name)
