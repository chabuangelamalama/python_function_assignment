
student_name =input("Enter student name:"  )
backend_mark= float(input("Enter backend mark:"  ))
frontend_mark= float(input("Enter frontend mark:"  ))
design_mark = float(input("Enter design mark:"  ))

def calculate_average(backend_mark, frontend_mark, design_mark):
    calculate = (backend_mark + frontend_mark + design_mark)/3
    return calculate

def get_grade(calculate_average):
    average = calculate_average(backend_mark, frontend_mark, design_mark)
    if average >= 80:
        return "A"

    elif average >= 70:
         return "B"
   
    elif average >= 60:
        return "C"

    elif average >= 50:
        return "D"

    else: 
        return "E"

def create_report(student_name, backend_mark, frontend_mark, design_mark, calculate_average,get_grade):
    avg = calculate_average(backend_mark, frontend_mark, design_mark)
    grade = get_grade(calculate_average)

    report = {
        "Student name": student_name,
        "Backend Mark": backend_mark,
        "Frontend Mark":frontend_mark,
        "Design Mark": design_mark,
        "Average": round((calculate_average(backend_mark, frontend_mark, design_mark)),2),
        "Final Grade": get_grade(calculate_average)
    }
    return report

print(create_report(student_name, backend_mark, frontend_mark, design_mark, calculate_average,get_grade))


