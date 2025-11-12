from django.db import models

class Department(models.Model):
    department_id = models.IntegerField(primary_key=True)
    department_name = models.CharField(max_length=100)

    class Meta:
        db_table = "departments"

    def __str__(self):
        return f"{self.department_name} ({self.department_id})"


class EmployeeDetails(models.Model):
    # Using 'id' as default primary key would conflict with your 'Id' in pdf;
    # If you want employee_id as primary key, use primary_key=True
    employee_id = models.IntegerField(primary_key=True)  # matches Id in your PDF
    name = models.CharField(max_length=200)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, db_column='department_id', related_name='employees')

    class Meta:
        db_table = "employee_details"

    def __str__(self):
        return f"{self.name} ({self.employee_id})"
