from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Student,Book,Blog,Car,Tutor
from rest_framework import status as error
from .serializer import StudentSerializer,BookSerializer,CarSerializer,BlogSerializer,TutorSerializer
# Create your views here.


@api_view(['GET',"POST"])
def Qudratjon(request):
    cars = Car.objects.all()
    books = Book.objects.all()
    blogs = Blog.objects.all()
    students = Student.objects.all()
    tutors = Tutor.objects.all()
    # Models from .models

    list_cars = CarSerializer(cars,many=True)
    list_books = BookSerializer(books,many=True)
    list_blogs = BlogSerializer(blogs,many=True)
    list_tutor = TutorSerializer(tutors,many=True)
    list_students = StudentSerializer(students,many=True)

    list_cars = CarSerializer(data=request.data)
    list_books = BookSerializer(data=request.data)
    list_blogs = BlogSerializer(data=request.data)
    list_tutor = TutorSerializer(data=request.data)
    list_students = StudentSerializer(data=request.data)
    if request.method == "POST":
        model = request.data.get('model')
        menu = request.data.get("menu")
        action = request.data.get('action')
        list_cars = CarSerializer(data=request.data)
        list_books = BookSerializer(data=request.data)
        list_blogs = BlogSerializer(data=request.data)
        list_tutor = TutorSerializer(data=request.data)
        list_students = StudentSerializer(data=request.data)
        print(model,menu,action)

        
  #      if model is not None and action is None or model is None and action is not None or model is None and action is None :
  #          menu = True
        
        if model == 1 and action == 1:
            name = request.data.get("name")
            desc = request.data.get("desc")
            price = request.data.get("price")
            year = request.data.get("year")
            if name is None:
                return Response({'status':False,'message':'name does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if desc is None:
                return Response({'status':False,'message':'desc does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if price is None:
                return Response({'status':False,'message':'price does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if year is None:
                return Response({'status':False,'message':'year does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if list_cars.is_valid():
                list_cars.save()
                return Response({'status':True,'message':'Car create'},status=error.HTTP_201_CREATED)
            else:
                return Response({'message':['Your Data Not Created Please TRY AGAIN']},status=error.HTTP_409_CONFLICT)
        if model == 2 and action == 1:
            title = request.data.get("title")
            desc = request.data.get("desc")
            price = request.data.get("price")                                                                           
            author = request.data.get("author")
            if title is None:
                return Response({'status':False,'message':'title does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if desc is None:
                return Response({'status':False,'message':'desc does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if price is None:
                return Response({'status':False,'message':'price does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if author is None:
                return Response({'status':False,'message':'author does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if list_books.is_valid():
                list_books.save()
                return Response({'status':True,'message':'Book create'},status=error.HTTP_201_CREATED)
            else:
                return Response({'message':['Your Data Not Created Please TRY AGAIN']},status=error.HTTP_409_CONFLICT)                
        if model == 3 and action == 1:
            fullname = request.data.get('fullname')
            year = request.data.get('year')
            phone = request.data.get('phone')
            if fullname is None:
                return Response({'status':False,'message':'fullname does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if year is None:
                return Response({'status':False,'message':'year does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if phone is None:
                return Response({'status':False,'message':'phone does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if list_students.is_valid() :
                list_students.save()   
                return Response({'status':True,'message':'Student create'},status=error.HTTP_201_CREATED)
            else:
                return Response({'message':['Your Data Not Created Please TRY AGAIN']},status=error.HTTP_409_CONFLICT)
        if model == 4 and action == 1:
            title = request.data.get("title")
            desc = request.data.get("desc")
            author = request.data.get("author")
            if title is None:
                return Response({'status':False,'message':'title does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if desc is None:
                return Response({'status':False,'message':'desc does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if author is None:
                return Response({'status':False,'message':'author does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if list_blogs.is_valid():
                list_blogs.dave()
                return Response({'status':True,'message':'Student create'},status=error.HTTP_201_CREATED)
            else:
                return Response({'message':['Your Data Not Created Please TRY AGAIN']},status=error.HTTP_409_CONFLICT)
        if model == 5 and action == 1:
            name = request.data.get("name")
            desc = request.data.get("desc")
            price = request.data.get("price")
            location = request.data.get("location")
            education = request.data.get("education")
            age_limit = request.data.get("age_limit")
            if name is None:
                return Response({'status':False,'message':'name does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if desc is None:
                return Response({'status':False,'message':'desc does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if price is None:
                return Response({'status':False,'message':'price does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if location is None:
                return Response({'status':False,'message':'location does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if education is None:
                return Response({'status':False,'message':'education does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if age_limit is None:
                return Response({'status':False,'message':'age_limit does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
            if list_tutor.is_valid():
                list_tutor.save()
                return Response({'status':True,'message':'Student create'},status=error.HTTP_201_CREATED)
            else:
                return Response({'message':['Your Data Not Created Please TRY AGAIN']},status=error.HTTP_409_CONFLICT)
#<========================================================================================================>
        if model is not None and action is not None:    
            if int(model) < 1 or int(model) > 5 or int(action) < 1 or int(action) >4:
                return Response({'message':[
                                ' |404| && Your Model Found &&',
                                f'<({model})-----| !!! Not FOUND !!! |-------->',
                                f"There isn't a models with ===>{model}<=== number "],},status=error.HTTP_404_NOT_FOUND)
        #error checker
        if model == 1 and action == 4:
            return Response({'message':[
                            ' |200| && Your Model Found &&',
                            '<(1)-----| Cars |-------->',],
                            "data":list_cars})
        if model == 2 and action == 4:
            return Response({'message':[
                            ' |200| && Your Model Found &&',
                            '<(1)-----| Books |-------->',],
                            "data":list_books})
#DONE 3 MODEL
        if model == 3 and action == 4:
            return Response({'message':[
                            ' |200| && Your Model Found &&',
                            '<(1)-----| Students |-------->',],
                            "data":list_students.data})
        if model == 4 and action == 4:
            return Response({'message':[
                            ' |200| && Your Model Found &&',
                            '<(1)-----| Blogs |-------->',],
                            "data":list_blogs})
        if model == 5 and action == 4:
            return Response({'message':[
                            ' |200| && Your Model Found &&',
                            '<(1)-----| Tutor |-------->',],
                            "data":list_tutor})
        # filter of model
        if menu is True:
            return Response({'message':[
                              '____________________________1_________________________________________________________________________',
                              '!!! YOU NEED TO ENTER YOUR ACTION LIKE MODEL !!!'
                              '<------| Your ACTIONS | ------>',
                              '<(1)---| Create       | ------>',
                              '<(2)---| Update   DEMO| ------>',
                              '<(3)---| Delete   DEMO| ------>',
                              '<(4)---| View         | ------>',
                              "____________________________2________________________________________________________________________",
                              '!!! YOU NEED TO ENTER THE NUMBER OF THE MODEL in field model ( FOR EXAMPLE model:1-5 !!!',
                              '<------| We have 5 models |------> ',
                              '<(1)-----| Cars     |--------VALUES name,desc,price,year,is_active>',
                              '<(2)-----| Books    |--------VALUES title,desc,price,author,is_active>',
                              '<(3)-----| Students |--------VALUES fullname,year,phone,is_active>',
                              '<(4)-----| Blogs    |--------VALUES title,desc,author,is_active>',
                              '<(5)-----| Tutor    |--------VALUES name,desc,price,location,education,age_limit,is_active>',
                              "",
                              '<-----| PLEASE CHOOSE A NUMBER TO SELECT DATA OF CHOOSED MODEL |----->',
                              '____________________________3________________________________________________________________________',
                              'IF YOU SELECT CREATE OR DELETE OR UPDATE WRITE IN THIS FIELD',
                              'YOU NEED TO WRITE VALUES TO YOUR SELECTED MODEL TO CREATE OR UPDATE OR DELETE '
                              ]})
#<========================================================================================================>
        
                              

    return Response({'message':['<------| We have 5 models |------> ',
                     '<(1)-----| Cars     |-------->',
                     '<(2)-----| Books    |-------->',
                     '<(3)-----| Students |-------->',
                     '<(4)-----| Blogs    |-------->',
                     '<(5)-----| Tutor    |-------->',
                     '<------| We have 5 models with values |------> ',
                     '<(1)-----| Cars     |--------VALUES name,desc,price,year,is_active>',
                     '<(2)-----| Books    |--------VALUES title,desc,price,author,is_active>',
                     '<(3)-----| Students |--------VALUES fullname,year,phone,is_active>',
                     '<(4)-----| Blogs    |--------VALUES title,desc,author,is_active>',
                     '<(5)-----| Tutor    |--------VALUES name,desc,price,location,education,age_limit,is_active>',]})

class Qudratillo():
    @api_view(['GET','PUT'])
    def update(request,pk=None):
        if request.method == "PUT":
            model = request.data.get('model')
            if pk is not None:
                if model is not None:
                    if model < 1 or model > 5:       
                        if model == 1 :
                            
                            name = request.data.get('name')
                            desc = request.data.get('desc')
                            price = request.data.get('price')
                            year = request.data.get('year')
                            is_active = request.data.get('is_active')

                            if name is None:
                                return Response({'status':False,'message':'name does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if desc is None:
                                return Response({'status':False,'message':'desc does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if price is None:
                                return Response({'status':False,'message':'price does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if year is None:
                                return Response({'status':False,'message':'year does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if is_active is None:
                                Car.objects.update(
                                name = name,
                                desc = desc,
                                price = price,
                                year = year,
                                
                                )
                            else:
                                Car.objects.update(
                                    name = name,
                                    desc = desc,
                                    price = price,
                                    year = year,
                                    is_active = is_active
                                    )
                                
                            return Response({'status':True,'message':'Car create'},status=error.HTTP_201_CREATED)
                        if model == 2 :
                            title = request.data.get('title')
                            desc = request.data.get('desc')
                            price = request.data.get('price')
                            author = request.data.get('author')
                            is_active = request.data.get('is_active')

                            if title is None:
                                return Response({'status':False,'message':'title does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if desc is None:
                                return Response({'status':False,'message':'desc does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if price is None:
                                return Response({'status':False,'message':'price does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if author is None:
                                return Response({'status':False,'message':'author does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if is_active is None:
                                Car.objects.update(
                                title = title,
                                desc = desc,
                                price = price,
                                author = author,
                            
                                
                                )
                            else:
                                Car.objects.update(
                                    title = title,
                                    desc = desc,
                                    price = price,
                                    author = author,
                                    is_active = is_active
                                    )
                        if model == 3 :
                            fullname = request.data.get('fullname')
                            year = request.data.get('year')
                            phone = request.data.get('phone')
                            is_active = request.data.get('is_active')

                            if fullname is None:
                                return Response({'status':False,'message':'fullname does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if year is None:
                                return Response({'status':False,'message':'year does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if phone is None:
                                return Response({'status':False,'message':'phone does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if is_active is None:
                                Car.objects.update(
                                    
                                fullname = fullname,
                                year = year,
                                phone = phone,
                                
                                )
                            else:
                                Car.objects.update(
                                    fullname = fullname,
                                    year = year,
                                    phone = phone,
                                    is_active = is_active
                                    )          
                        if model == 4 :
                            title = request.data.get('title')
                            desc = request.data.get('desc')
                            author = request.data.get('author')
                            is_active = request.data.get('is_active')

                            if title is None:
                                return Response({'status':False,'message':'title does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if desc is None:
                                return Response({'status':False,'message':'desc does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if author is None:
                                return Response({'status':False,'message':'author does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if is_active is None:
                                Car.objects.update(
                                    
                                title = title,
                                desc = desc,
                                author = author,
                                
                                )
                            else:
                                Car.objects.update(
                                    title = title,
                                    desc = desc,
                                    author = author,
                                    is_active = is_active

                                )
                        if model == 5 :
                            name = request.data.get('name')
                            desc = request.data.get('desc')
                            price = request.data.get('price')
                            location = request.data.get('location')
                            education = request.data.get('education')
                            age_limit = request.data.get('age_limit')
                            is_active = request.data.get('is_active')

                            if name is None:
                                return Response({'status':False,'message':'name does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if desc is None:
                                return Response({'status':False,'message':'desc does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if price is None:
                                return Response({'status':False,'message':'price does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if location is None:
                                return Response({'status':False,'message':'location does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if education is None:
                                return Response({'status':False,'message':'education does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if age_limit is None:
                                return Response({'status':False,'message':'age_limit does not exists'},status=error.HTTP_406_NOT_ACCEPTABLE)
                            if is_active is None:
                                Car.objects.update(
                                    
                                name = name,
                                desc = desc,
                                price = price,
                                location = location,
                                education = education,
                                age_limit = age_limit,
                                
                                )
                            else:                    
                                Car.objects.update(
                                    name = name,
                                    desc = desc,
                                    price = price,
                                    location = location,
                                    education = education,
                                    age_limit = age_limit,
                                    is_active = is_active

                                )
            return Response({'message':['Its response put']})
        else:
            return Response({'message':['HELLO :) Its Update Field !!!',
                                        "<=======================2========================>",
                                        "1)Please enter a a id of selected in url !!!",
                                        'EXAMPLE : 127.27.01.8000/update/1',
                                        '2) Select a model which you want to update',
                                        'EXAMPLE: model:1-5,',
                                        "<=======================2========================>",
                                        '<--------| We have 5 models |------> ',
                                        '<(1)-----| Cars     |--------VALUES name,desc,price,year,is_active>',
                                        '<(2)-----| Books    |--------VALUES title,desc,price,author,is_active>',
                                        '<(3)-----| Students |--------VALUES fullname,year,phone,is_active>',
                                        '<(4)-----| Blogs    |--------VALUES title,desc,author,is_active>',
                                        '<(5)-----| Tutor    |--------VALUES name,desc,price,location,education,age_limit,is_active>',
                                        "",]})


class CorrectVersion():
    @api_view(['GET',"POST"])
    def MenuView(request):
        model = request.data.get('model')
        menu = request.data.get("menu")
        action = request.data.get('action')
        if (menu is not None and action is None) or model is None:
            action = 4
            model = 1
            return Response({'message':[
                              '____________________________1_________________________________________________________________________',
                              '!!! YOU NEED TO ENTER YOUR ACTION LIKE MODEL !!!'
                              '<------| Your ACTIONS | ------>',
                              '<(1)---| Create       | ------>',
                              '<(2)---| Update   DEMO| ------>',
                              '<(3)---| Delete   DEMO| ------>',
                              '<(4)---| View         | ------>',
                              "____________________________2________________________________________________________________________",
                              '!!! YOU NEED TO ENTER THE NUMBER OF THE MODEL in field model ( FOR EXAMPLE model:1-5 !!!',
                              '<------| We have 5 models |------> ',
                              '<(1)-----| Cars     |--------VALUES name,desc,price,year,is_active>',
                              '<(2)-----| Books    |--------VALUES title,desc,price,author,is_active>',
                              '<(3)-----| Students |--------VALUES fullname,year,phone,is_active>',
                              '<(4)-----| Blogs    |--------VALUES title,desc,author,is_active>',
                              '<(5)-----| Tutor    |--------VALUES name,desc,price,location,education,age_limit,is_active>',
                              "",
                              '<-----| PLEASE CHOOSE A NUMBER TO SELECT DATA OF CHOOSED MODEL |----->',
                              '____________________________3________________________________________________________________________',
                              'IF YOU SELECT CREATE OR DELETE OR UPDATE WRITE IN THIS FIELD',
                              'YOU NEED TO WRITE VALUES TO YOUR SELECTED MODEL TO CREATE OR UPDATE OR DELETE '
                              ]})
        cars = Car.objects.all()
        books = Book.objects.all()
        blogs = Blog.objects.all()
        students = Student.objects.all()
        tutors = Tutor.objects.all()
        try :
            if request.method == "GET":
                if model == 1 and action == 4:
                    serializer = CarSerializer(cars,many=True)
                elif model == 2 and action == 4:
                    serializer = BookSerializer(books,many=True)
                elif model == 3 and action == 4:
                    serializer = StudentSerializer(students,many=True)
                elif model == 4 and action == 4:
                    serializer = BlogSerializer(blogs,many=True)
                elif model == 5 and action == 4:
                    serializer = TutorSerializer(tutors,many=True)
                try:
                    return Response({'message':[
                                ' |200| && Your Model Found &&',
                                '<(#)-------| Model |-------->',],
                                "data":serializer.data},status=error.HTTP_200_OK)
                except:
                    return Response({'message':[
                                ' |404| && Your Model Found &&',
                                    ]},status=error.HTTP_404_NOT_FOUND)
                
                
            if request.method == "POST":

                if model == 1 and action == 1:
                    serializer = CarSerializer(data=request.data)
                elif model == 2 and action == 1:
                    serializer = BookSerializer(data=request.data)
                elif model == 3 and action == 1:
                    serializer = StudentSerializer(data=request.data)
                elif model == 4 and action == 1:
                    serializer = BlogSerializer(data=request.data)
                elif model == 5 and action == 1:
                    serializer = TutorSerializer(data=request.data)
                
                
                if serializer.is_valid():
                    serializer.save()
                    
                    return Response({'message':[
                                ' |201| && Your Model Created &&',
                                '<(#)-------| Model |-------->',],
                                "data":serializer.data},status=error.HTTP_201_CREATED)
                else:
                    return Response({'data':serializer.errors,'message':[
                                
                                ' |404| && Your Model not acceptble please enter values correctly &&',
                                '<------| We have 5 models with values |------> ',
                                '<(1)-----| Cars     |--------VALUES name,desc,price,year,is_active>',
                                '<(2)-----| Books    |--------VALUES title,desc,price,author,is_active>',
                                '<(3)-----| Students |--------VALUES fullname,year,phone,is_active>',
                                '<(4)-----| Blogs    |--------VALUES title,desc,author,is_active>',
                                '<(5)-----| Tutor    |--------VALUES name,desc,price,location,education,age_limit,is_active>',]},status=error.HTTP_404_NOT_FOUND)
        except UnboundLocalError:
            return Response({'message':[
                                ' |404| && Your ACTION or METHOD is not acceptble please enter values correctly &&',    
            ]})
    @api_view(['GET','PUT'])
    def ObjectView(request,pk):
        if request.method == "GET":
            pass

        