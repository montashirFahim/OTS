from django.shortcuts import render, redirect
from django.template import loader
from django.http import HttpResponse, HttpResponseRedirect
from OTS.models import Candidate, Question, Result
import random

# Home or Welcome Page
def welcome(request):
    return render(request, 'welcome.html')

# Show Candidate Registration Form
def candidateRegistrationFrom(request):
    return render(request, 'registration_form.html')

def candidateRegistration(request):
    if request.method=='POST':
        username = request.POST['username']
        #check if username already exists
        if Candidate.objects.filter(username=username).exists():
            userstatus = 1 # Username already exists
        else:
            candidate = Candidate()
            candidate.username = username
            candidate.password = request.POST['password']
            candidate.name = request.POST['name']
            candidate.save()
            userstatus = 2 # Registration Successful
    else:
        userstatus = 3 # Invalid Request Method
    
    context = {
        'userStatus': userstatus 
    }
    res = render(request, 'registration.html', context)
    return res

def loginView(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        candidate = Candidate.objects.filter(username=username, password=password)
        if len(candidate) == 0:
            loginError = "Invalid username or password"
            res = render(request, 'login.html', {'loginError': loginError})
        else:
            request.session['username'] = candidate[0].username
            request.session['name'] = candidate[0].name
            res = HttpResponseRedirect("/OTS/home/")
    else:
        res = render(request, 'login.html')
    
    return res
        
def candidateHome(request):
    if 'name' not in request.session.keys():
        res = HttpResponseRedirect("OTS/login/")
        return res
    res = render(request, 'home.html')
    return res

def testPaper(request):
    if 'name' not in request.session.keys():
        res = HttpResponseRedirect("OTS/login/")
        return res
    #fetch question from db table
    n = int(request.GET['n'])
    questions = list(Question.objects.all())
    random.shuffle(questions)
    q_list = questions[:n]
    context = {
        'questions': q_list
    }
    res = render(request, 'test_paper.html', context)
    return res
def calculateTestResult(request):
    if 'name' not in request.session.keys():
        res = HttpResponseRedirect("OTS/login/")
        return res
    total_attempt = 0
    total_right = 0
    total_wrong = 0
    qid_list = []

    for k in request.POST:
        if k.startswith('qno'):
            qid_list.append(int(request.POST[k]))
    
    for n in qid_list:
        question = Question.objects.get(qid=n)
        try:
            if question.ans == request.POST['ans'+str(n)]:
                total_right += 1
            else:
                total_wrong += 1
            total_attempt += 1
        except:
            pass
        points = (total_right - total_wrong)/len(qid_list) * 10

        #store result in db
        result = Result()
        result.username = Candidate.objects.get(username = request.session['username'])
        result.attempt = total_attempt
        result.right = total_right
        result.wrong = total_wrong
        result.points = points
        result.save()
        #update candidate table
        candidate = Candidate.objects.get(username = request.session['username'])
        candidate.test_attempted += 1
        candidate.points += points
        candidate.save()

        res = HttpResponseRedirect("/OTS/result/")
        return res

def testResultHistory(request):
    pass

def showTestResult(request):
    pass

def logoutView(request):
    if 'name' in request.session.keys():
        del request.session['username']
        del request.session['name']
    res = HttpResponseRedirect("/OTS/login/")
    return res

