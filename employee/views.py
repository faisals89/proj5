from django.shortcuts import render

def get_employee(request):
    employees = [
        {"id": 1, "name": "Ahmed", "position": "Developer", "salary": 9000, "email": "ahmed@mail.com"},
        {"id": 2, "name": "Sara", "position": "Designer", "salary": 7000, "email": "sara@mail.com"},
        {"id": 3, "name": "Ali", "position": "Manager", "salary": 12000, "email": "ali@mail.com"},
        {"id": 4, "name": "Mona", "position": "HR", "salary": 6000, "email": "mona@mail.com"},
    ]
    return render(request, "employee.html", {"employees": employees})