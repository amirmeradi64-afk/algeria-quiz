import random

def greet_user():
    print("*" * 50)
    print("Welcome to Amir's Quiz !")
    print("*" * 50)

questions = [
    {"question": "What's the capital city of Algeria?", "options": ["1) Algiers", "2) Oran", "3) Annaba", "4) Cape Town"], "answer": "1"},
    {"question": "What is the date of Algeria's Independence Day?", "options": ["1) 19th March 1962", "2) 1st November 1954", "3) 5th July 1962", "4) 5th July 1830"], "answer": "3"},
    {"question": "What's the name of this function: f(x)=ax+b ?", "options": ["1) Proportional Function", "2) General Linear Function", "3) Quadratic Function", "4) Exponential Function"], "answer": "2"},
    {"question": "What is the solution of: 12*12 ?", "options": ["1) 122", "2) 234", "3) 144", "4) 156"], "answer": "3"},
    {"question": "Who was the first president of Algeria?", "options": ["1) Ahmed Ben Bella", "2) Houari Boumédiène", "3) Chadli Bendjedid", "4) Joe Biden"], "answer": "1"},
    {"question": "What's the highest mountain in Algeria?", "options": ["1) Mount Tahat", "2) Djebel Chélia", "3) Lalla Khedidja", "4) Mount Everest"], "answer": "1"},
    {"question": "What's the largest state in Algeria?", "options": ["1) Algiers", "2) Tamanrasset", "3) Adrar", "4) California"], "answer": "2"},
    {"question": "Who's the richest man in Algeria?", "options": ["1) Issad Rebrab", "2) Ali Hadad", "3) Elon Musk", "4) Djilali Mehri"], "answer": "1"},
]
def shuffle_quiz():
    random.shuffle(questions)
def run_quiz():
    score=0
    for q in questions:
        print(q["question"])
        for options in q["options"]:
            print(options)
        try :
            user_answer=str(input("Choose an anwser (1/2/3/4): "))
            if user_answer==q["answer"]:
                print("✅ You got it right !")
                score+=1
            elif user_answer!=q["answer"] :
                print("❌ You got it wrong !")
                score+=0
        except:
            print("Please enter an right input (1/2/3/4)")
    return score
def grading_quiz(score):
    total=len(questions)
    print(f"Your score is: {score}/{total}")
    if score==total:
        print("✨Exellent! Your grade is A !")
    elif score>= total*0.8:
        print("Your grade is B ! Good job !")
    elif score>=total*0.6:
        print("Your grade is C , average .")
    elif score>=total*0.4:
        print("Your grades is D , you parely passed...")
    else :
        print("Your grade is F ! Study more bro")
# Runing :
greet_user()
shuffle_quiz()
Final_grade=run_quiz()
grading_quiz(score=Final_grade)