# Create the tuple
fruits=("apple","banana","cherry")
# Print the second item
print(fruits[1])
#update the tuple
x=list(fruits)
x[0]="orange"
fruits=tuple(x)
# Print the updated tuple
print(fruits)
# Print the number of items
print(len(fruits))
# Unpack the tuple
(a,b,c)=fruits
# Print b
print(b)

