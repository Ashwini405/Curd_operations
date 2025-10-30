from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from .models import employee
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.

# to get data:
def Get_user(req):
    if req.method=="GET":
        stud_data=employee.objects.all().values()
        # print(stud_data)
        return JsonResponse({"data":list(stud_data)})
    

# To post data:
@csrf_exempt
def req_user(req):
    if req.method=="POST":
        user_data=json.loads(req.body) #to get data from postman   (data is json data)
        emp_id=user_data.get("id")     #To get id
        emp_name=user_data.get("name")   #To get name
        emp_age=user_data.get("age")       #to get age
        employee.objects.create(id=emp_id,name=emp_name,age=emp_age)   #To create record in database
        return HttpResponse("successfully login")            #to show response in postman
        
        # To update data:
# @csrf_exempt
# def update_user(req,id):
    
#     try:
#         emp_exist=employee.objects.get(id=id)
#         user_data=json.loads(req.body)
        


#         if emp_exist:
#             if "emp_id" in user_data:
#                 emp_exist.emp_id=user_data["emp_id"]
#             if "emp_name" in user_data:
#                 emp_exist.emp_name=user_data["emp_name"]
#             if "emp_age" in user_data:
#                 emp_exist.emp_age=user_data["emp_age"]
#             emp_exist.save()
#             return JsonResponse({"success":"user_updated"})
#     except:
#         return JsonResponse({"error":"user not found"})



# To update user:

@csrf_exempt
def update_user(req, id):
    
    try:
        data = json.loads(req.body)
        emp = employee.objects.get(id=id)
        

        if "name" in data:
            emp.name = data["name"]
        if "age" in data:
            emp.age = data["age"]

        emp.save()
        return JsonResponse({"success": "updated"})
    except :
       
        return JsonResponse({"error": "not found"})



#to delete user:

@csrf_exempt
def delete_user(req, id):
    try:
        emp = employee.objects.get(id=id)
        emp.delete()
        return JsonResponse({"s":"u"})
    except:
        return HttpResponse("user not found")