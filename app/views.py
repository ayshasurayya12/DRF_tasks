from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student
import json

@csrf_exempt
def student_api(request):

    if request.method == "GET":
        students = Student.objects.all()

        data = []
        for student in students:
            data.append({
                "id": student.id,
                "name": student.name,
                "age": student.age,
                "email": student.email
            })

        return JsonResponse(data, safe=False)

    elif request.method == "POST":
        body = json.loads(request.body)

        student = Student.objects.create(
            name=body["name"],
            age=body["age"],
            email=body["email"]
        )

        return JsonResponse({
            "message": "Student added successfully",
            "id": student.id
        })