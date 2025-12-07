tree1 = 98
tree2 = 99
tree3 = 100
tree4 = 101
tree5 = 102

sum = tree1+tree2+tree3+tree4+tree5
average = sum/5
print("The average height is", average)


amount = int(input("Please Enter Amount for Withdraw :"))

note_1 = amount//100
note_2 = (amount%100)//50
note_3 = ((amount%100)%50)//10
note_4 = (((amount%100)%50)%10)//5

print("note of 100 rupee", note_1)
print("note of 50 rupee", note_2)
print("note of 10 rupee", note_3)
print("note of 5 rupee", note_4)

print("Enter marks obtained in 4 subjects: ")
math = int(input("maths: "))
english = int(input("english: "))
science = int(input("science: "))
hindi = int(input("hindi: "))


sum =  math+hindi+science+english

perc = (sum/400)*100

print(perc)