from django.urls import path
from . import views

urlpatterns = [
    path("students/",views.studentsView),
    path("students/<int:pk>/",views.StudentsDetailView), #GET,PUT,DELET

    # class based urls
    path("employees/", views.Employees.as_view()),
    path("employees/<int:pk>/",views.EmployeeDetials.as_view()),
]

