from django.shortcuts import get_object_or_404
from rest_framework import serializers, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, inline_serializer
from .models import Student
from .serializers import StudentSerializer


StudentResponseSchema = inline_serializer(
    name='StudentResponse',
    fields={
        'status_code': serializers.IntegerField(),
        'message': serializers.CharField(),
        'data': StudentSerializer(),
    },
)
StudentListResponseSchema = inline_serializer(
    name='StudentListResponse',
    fields={
        'status_code': serializers.IntegerField(),
        'message': serializers.CharField(),
        'data': StudentSerializer(many=True),
    },
)
DeleteResponseSchema = inline_serializer(
    name='DeleteResponse',
    fields={
        'status_code': serializers.IntegerField(),
        'message': serializers.CharField(),
    },
)


@extend_schema(responses={200: StudentListResponseSchema})
@api_view(['GET'])
def student_list(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response({
        'status_code': status.HTTP_200_OK,
        'message': 'Students retrieved successfully.',
        'data': serializer.data,
    }, status=status.HTTP_200_OK)


@extend_schema(
    request=StudentSerializer,
    responses={201: StudentResponseSchema},
)
@api_view(['POST'])
def student_create(request):
    serializer = StudentSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({
        'status_code': status.HTTP_201_CREATED,
        'message': 'Student created successfully.',
        'data': serializer.data,
    }, status=status.HTTP_201_CREATED)


@extend_schema(responses={200: StudentResponseSchema})
@api_view(['GET'])
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    serializer = StudentSerializer(student)
    return Response({
        'status_code': status.HTTP_200_OK,
        'message': 'Student retrieved successfully.',
        'data': serializer.data,
    }, status=status.HTTP_200_OK)


@extend_schema(
    request=StudentSerializer,
    responses={200: StudentResponseSchema},
)
@api_view(['PUT'])
def student_put(request, pk):
    student = get_object_or_404(Student, pk=pk)
    serializer = StudentSerializer(student, data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({
        'status_code': status.HTTP_200_OK,
        'message': 'Student updated successfully.',
        'data': serializer.data,
    }, status=status.HTTP_200_OK)


@extend_schema(
    request=StudentSerializer(partial=True),
    responses={200: StudentResponseSchema},
)
@api_view(['PATCH'])
def student_patch(request, pk):
    student = get_object_or_404(Student, pk=pk)
    serializer = StudentSerializer(student, data=request.data, partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({
        'status_code': status.HTTP_200_OK,
        'message': 'Student partially updated successfully.',
        'data': serializer.data,
    }, status=status.HTTP_200_OK)


@extend_schema(responses={200: DeleteResponseSchema})
@api_view(['DELETE'])
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return Response({
        'status_code': status.HTTP_200_OK,
        'message': 'Student deleted successfully.',
    }, status=status.HTTP_200_OK)
