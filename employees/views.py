from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from .models import Department, EmployeeDetails
from .serializers import DepartmentSerializer, EmployeeDetailsSerializer
from django.shortcuts import get_object_or_404

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    lookup_field = "department_id"


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = EmployeeDetails.objects.select_related("department").all()
    serializer_class = EmployeeDetailsSerializer
    lookup_field = "employee_id"

    # Example custom action if you prefer /employee/get_by_query/
    @action(detail=False, methods=["get"])
    def by_query(self, request):
        """
        /api/employee/employeeDetails/by_query/?employee_id=101
        """
        eid = request.query_params.get("employee_id")
        if not eid:
            return Response({"detail": "employee_id query param required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            eid = int(eid)
        except ValueError:
            return Response({"detail": "employee_id must be integer"}, status=status.HTTP_400_BAD_REQUEST)

        employee = get_object_or_404(EmployeeDetails, employee_id=eid)
        serializer = self.get_serializer(employee)
        return Response(serializer.data)
