students = ["roshan", "krishnan", "siva", "Kumar"]

print("Original List:", students)

students.append("Arun")
print("After Adding:", students)

students.insert(1, "Vijay")
print("After Inserting:", students)

students.remove("Kumar")
print("After Removing:", students)

students[0] = "David"
print("After Updating:", students)

students.pop(2)
print("After Pop:", students)

print("Final List:", students)

    