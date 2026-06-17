from google import genai                                      #google AI library having gemini

client=genai.Client(api_key="YOUR API KEY")            #messenger between python and gemini

clas = input("enter your class : ")
subject = input("enter your subject name: ")
chapter = input("enter your chapter name: ")
topic = input("enter your topic name: ")
goal = input("enter your goal: ")
current_level = input("enter your current level: ")
time_per_day = int(input("enter your time_per_day in hrs: "))
total_time = int(input("enter your total time in days: "))

class Student:
    def __init__(self, clas, subject, chapter, topic, goal, current_level, time_per_day, total_time):
        self.clas = clas
        self.subject = subject
        self.chapter = chapter
        self.topic = topic
        self.goal = goal
        self.current_level = current_level
        self.time_per_day = time_per_day
        self.total_time = total_time

    def student_details(self):
        print(self.clas)
        print(self.subject)
        print(self.chapter)
        print(self.topic)
        print(self.goal)
        print(self.current_level)
        print(self.time_per_day)
        print(self.total_time)
    
Student1=Student(clas,subject,chapter,topic,goal,current_level,time_per_day,total_time)
# # print(Student1.goal)
# Student1.student_detail()

class Studycoach:
    pass
    def __init__(self,Student):
        self.Student=Student

    def generate_prompt(self):
        prompt=f"""You are an expert Active Learning Coach and Study Mentor.

Below are the details of a student:

Class:{self.Student.clas}
Subject:{self.Student.subject}
Chapter:{self.Student.chapter}
Topic:{self.Student.topic}
Goal:{self.Student.goal}
Current Level:{self.Student.current_level}
Time Available Per Day:{self.Student.time_per_day}
Total Time Available:{self.Student.total_time}

Based on the student's details, create a personalized study plan.

Your response must include:

1. Learning Strategy
   
   - Explain the best way to learn this subject and topic.
   - Recommend active learning techniques suitable for the student's goal and current level.
   - Explain why these techniques are effective.

2. Daily Study Plan
   
   - Create a realistic day-wise study schedule according to the time available.
   - Allocate time for learning, practice, revision, and self-testing.

3. Active Learning Activities
   
   - Suggest specific active learning methods such as active recall, spaced repetition, self-explanation, Feynman Technique, practice questions, teaching others, flashcards, mind maps, or problem-solving.
   - Recommend the most suitable techniques for this particular subject and topic.

4. Goal-Focused Preparation
   
   - Modify the study strategy according to the student's goal (school exam, board exam, competitive exam, placement preparation, etc.).
   - Explain what the student should focus on most.

5. Revision Plan
   
   - Create a revision schedule.
   - Explain the science behind revision, forgetting curves, and spaced repetition in simple language.
   - Suggest when and how the student should revise.

6. Common Mistakes to Avoid
   
   - Mention mistakes students usually make while studying this topic.
   - Suggest how to avoid them.

7. Motivation and Consistency Tips
   
   - Provide practical advice to maintain consistency and avoid procrastination.
   do not keep that longer than 10 lines.

Keep the advice practical, actionable, and personalized according to the student's details. Avoid generic study tips."""
        
        return prompt
    
    def show_details(self):
        print(self.Student.subject)

coach=Studycoach(Student1)
# coach.show_details()
prompt=(coach.generate_prompt())

try:
   response=client.models.generate_content(model="gemini-3.5-flash",contents=prompt)
   print("\n===== PERSONALISED STUDY PLAN =====\n")
   print(response.text)
except Exception as e:
    print("error:",e)
