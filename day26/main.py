numbers=[3,4,5]
ne_no=[n+1 for n in numbers]
print(ne_no)
no=range(1,5)
list=[2*n for n in no]
print(list)
import random
names=["rahul","ram","shyam","dharam"]

new_marksheet={student:random.randint(1,100) for student in names}
print(new_marksheet)
passed_stu={students:score for(students,score) in new_marksheet.items() if score>60}
print(passed_stu)
