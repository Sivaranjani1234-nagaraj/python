quiz=[{
    "questions":"Which of these is not a core data type?",
    "options":["Lists","Dictionary","Tuples","class"],
    "answer":3
    },
    {
    "questions":"what is the data type of variable x in the following code x=[9,8,0,7,6]?",
    "options":["Lists","Dictionary","Tuples","Array"],
    "answer":0
    },
    {
    "questions":"which of the following function convert to a string x to float in python?",
    "options":["int(x)","float(x)","str(x)","long(x)"],
    "answer":1
    },
    {
    "questions":"which python datatype maintains the order of elements inserted?",
    "options":["Lists","Dictionary","set","Both 1 and 2"],
    "answer":3
    },
    {
    "questions":"Which of these is refer the current object in function?",
    "options":["__init__","this","self","super"],
    "answer":2
    }
    
    ]
print("welcome to Quiz")
score=0
for q in quiz:
    print(q['questions'])
    for opt in q['options']:
        print(opt)
    user_answer=int(input("enter the options 1-4:"))
    user_index = user_answer- 1
    if user_index == q["answer"]:
             print("Correct answer")
             score += 1
    else:
      print("Wrong answer")

print("Quiz completed")

def see_score():
    exit=input("you want see the score yes or no:")
    if(exit=='yes'):
       print(score)
    else:
        print("Thank you for particpating")
see_score() 

         
    

