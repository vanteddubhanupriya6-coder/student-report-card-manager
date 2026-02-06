import json
class Student:
    def __init__(self,id,name):
        self.id=id
        self.name=name
        self.subjects={}
    def add_subject(self,subject,marks):
        self.subjects[subject]=marks
        
    
    
    def calculate_average(self):
        
        if len(self.subjects)==0:
            return 0 
        
        total=sum(self.subjects.values())    
        average=total/len(self.subjects)
        return average
        
        
        
        
    def get_grade(self):
        avg=self.calculate_average()
        
        if avg>=75:
            grade="A-Excellent"
        elif  avg>=60 and  avg<75:
            grade="B-Good"
        elif  avg>=40 and  avg<60:
            grade="C-Average"
        else:
            grade="Fail"
        return grade
    
    
    def to_dict(self):
         return{
             "id":self.id,
             "name":self.name,
             "subjects":self.subjects
         }
     
    @classmethod 
    def from_dict(cls,data):
        student=cls(data["id"],data["name"])
        student.subjects=data["subjects"]
        return student
        
    
        
class GradeManager:
    def __init__(self):
        self.students=[]
    def add_student(self):
        name = input("Enter student name: ")
        student_id = len(self.students) + 1
        student = Student(student_id, name)

        num_subjects = int(input("Enter number of subjects: "))

        for i in range(num_subjects):
            subject = input("Enter subject name: ")
            marks = int(input("Enter marks: "))
            student.add_subject(subject, marks)
    
        self.students.append(student)
        print("Student added successfully")


    def update_score(self):
        student_id = int(input("Enter student ID to update: "))

        for student in self.students:
          if student.id == student_id:
            subject = input("Enter subject name: ")
            marks = int(input("Enter new marks: "))
            student.add_subject(subject, marks)
            print("Marks updated successfully")
            return

        print("Student not found")


    def view_report(self):
        student_id = int(input("Enter student ID to view report: "))
    
        for student in self.students:
            if student.id == student_id:
                print("Name:", student.name)
                print("Subjects and Marks:")
                for subject, marks in student.subjects.items():
                    print(subject, ":", marks)
    
                print("Average:", student.calculate_average())
                print("Grade:", student.get_grade())
                return

        print("Student not found")


    def delete_student(self):
        student_id = int(input("Enter student ID to delete: "))
    
        for student in self.students:
            if student.id == student_id:
                self.students.remove(student)
                print("Student deleted successfully")
                return
    
        print("Student not found")

    def save_to_file(self):
       
        data_to_save = []

        for student in self.students:
            data_to_save.append(student.to_dict())

        with open("grades.json", "w") as file:
            json.dump(data_to_save, file)

    def load_from_file(self):
        try:
            with open("grades.json","r") as file:
                data_from_file=json.load(file) 
            for item in data_from_file:
                student=Student.from_dict(item)
                self.students.append(student)
        except FileNotFoundError:
            self.students=[]
if __name__ == "__main__":
    manager = GradeManager()
    manager.load_from_file()

    while True:
        print("\n--- Student Report Card Manager ---")
        print("1. Add Student")
        print("2. Update Student Marks")
        print("3. View Student Report")
        print("4. Delete Student")
        print("5. Save and Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.update_score()
        elif choice == "3":
            manager.view_report()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            manager.save_to_file()
            print("Data saved. Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")
