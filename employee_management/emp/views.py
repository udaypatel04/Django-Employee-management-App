from django.shortcuts import redirect, render
from emp.models import Emp
from django.db.models import Q
from django.http import JsonResponse
import json

# Create your views here.
def emp_home(request):
    employees=Emp.objects.all()
    return render(request,"employee/emp_home.html",{'employees':employees})

def emp_add(request):
    
    if request.method=='POST':
        name=request.POST.get("name")
        dept=request.POST.get("dept")
        email=request.POST.get("email")
        salary=request.POST.get("salary")
          
        employee=Emp(name=name,department=dept,email=email,salary=salary)
        employee.save()
        return redirect("emp_home")
    else:
     return render(request,'employee/emp_add.html',{'title':'Add Employee'})
 
 
def emp_detail(request,id):
    employee=Emp.objects.get(id=id)
    return render(request,'employee/emp_detail.html',{'employee':employee,'title':'Employee Details'})

def emp_edit(request,id):
    if request.method=='POST':
        emp_id=request.POST.get("emp_id")
        employee=Emp.objects.get(id=emp_id)
        
        employee.name=request.POST.get("name")
        employee.department=request.POST.get("dept")
        employee.email=request.POST.get("email")
        employee.salary=request.POST.get("salary")
        
        employee.save()
        return redirect("emp_home")
        
    else:
        employee=Emp.objects.get(id=id)
        return render(request,'employee/emp_edit.html',{'employee':employee,'title':'Edit Employee Detail'})

def emp_delete(request,id):
     employee=Emp.objects.get(id=id)
     employee.delete()
     return redirect('emp_home')

 
def emp_search(request):
    data=json.loads(request.body)
    searchQuery=data.get('query',"")
    result=None
    if searchQuery:
        employees=Emp.objects.filter(
            Q(name__icontains=searchQuery)|
            Q(department__icontains=searchQuery)|
            Q(email__icontains=searchQuery)|
            Q(salary__icontains=searchQuery)
        )
        result=list(employees.values("id", "name", "department", "email","salary"))
    
        
    else:
        employees=Emp.objects.all()
        result=list(employees.values("id", "name", "department", "email","salary"))
        
    return JsonResponse(result,safe=False)
       