from rest_framework import serializers
from .models import Department, EmployeeDetails

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["department_id", "department_name"]

class EmployeeDetailsSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source="department.department_name", read_only=True)

    class Meta:
        model = EmployeeDetails
        fields = ["employee_id", "name", "department", "department_name"]
