# =========================
# Simple JsonResponse API
# =========================
from django.http import JsonResponse

def moon(request):
    return JsonResponse({'message': 'HI there'})


# =========================
# Student APIs using APIView
# =========================
from .models import Student
from .serializers import StudentSerializers
from rest_framework.views import APIView
from rest_framework.response import Response


class StudentAPIViews(APIView):
    def get(self, request):
        student = Student.objects.all()
        serializer = StudentSerializers(student, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StudentSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


class StudentDetailsAPIViews(APIView):
    def get(self, request, pk):
        student = Student.objects.get(id=pk)
        serializer = StudentSerializers(student)
        return Response(serializer.data)

    def put(self, request, pk):
        student = Student.objects.get(id=pk)
        serializer = StudentSerializers(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def delete(self, request, pk):
        student = Student.objects.get(id=pk)
        student.delete()
        return Response({'deleted': 'success'})


# =========================
# Building APIs with Generic Views
# =========================
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, CreateAPIView
from rest_framework.viewsets import ModelViewSet


class StudentListAPI(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializers


class StudentRetrieveAPI(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializers


class StudentModelAPI(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializers


class Register(CreateAPIView):
    serializer_class = StudentSerializers