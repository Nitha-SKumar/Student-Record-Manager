data = [
    {"name": "Anu", "marks": [80, 87, 98]},
    {"name": "Ann", "marks": [85, 86, 97]},
    {"name": "Meera", "marks": [92, 89, 95]}
]
#print(data)
#print(type(data))
#print(data[1])
#print(data[1]["name"])
#print(data[1]["marks"])
#print(data[1]["marks"][2])

#display students
def view_students():  
    for student in data:
        print("name:",student["name"],"marks:",student["marks"])
view_students()


print(data[0]["marks"])

topper_name = " "
highest_average = 0

for student in data:
    total = 0
    for mark in student["marks"]:
        total = total + mark
    average = total / len(student["marks"])
    if average > highest_average:
        highest_average = average
        topper_name = student["name"]
   
    print("Name:", student["name"], "\nMarks:", student["marks"], "\nTotal marks:", total, "\nAverage:", average, sep="")
    print("-----------------------------")
    
print("Topper:", topper_name, "\nHighest Average:", highest_average)

search_name="Anu"
found=False
for student in data:
    if student["name"] == search_name:
        found=True  
        print("Name:", student["name"], "\nMarks:", student["marks"], sep="")
        break

if not found:
    print("Student not found.")
    
update_name="Meera"
found=False
for student in data:
    if student["name"] == update_name:
        found=True  
        print("Name:", student["name"], "\nMarks:", student["marks"], sep="")
        M1=int(input("enter mark1"))
        M2=int(input("enter mark2"))
        M3=int(input("enter mark3"))
        new_marks=[M1,M2,M3]
        
        student["marks"]=new_marks
        print("Name:", student["name"], "\nMarks:", student["marks"], sep="")
        break

if not found:
    print("Student not found.")
 
delete_name="Kavya"
found=False
for student in data:
    if student["name"] == delete_name:
        found=True  
       
        print("Name:", student["name"], "\nMarks:", student["marks"], sep="")
        data.remove(student)
        break

if not found:
    print("Student not found.")
 
       
print(data)
    




