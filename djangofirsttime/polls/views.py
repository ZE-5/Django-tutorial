from django.shortcuts import render, get_object_or_404 # pyright: ignore[reportMissingModuleSource]


from django.http import HttpResponse # pyright: ignore[reportMissingModuleSource]

from .models import Question

from django.template import loader # type: ignore

# Create your views here.


def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    # output = ", ".join([q.question for q in latest_question_list])
    # return HttpResponse(output)
    # template = loader.get_template("polls/index.html")
    # context = {"latest_question_list": latest_question_list}
    # return HttpResponse(template.render(context, request)) #ALTERNATIVE (LONG VERSION; BELOW IS THE SHORTCUT)
    return render(request, "polls/index.html", {"latest_question_list": latest_question_list})


def detail(request, question_id):
    # return HttpResponse("You are looking at question %s" % question_id)
    # return render(request, "polls/detail.html", {"question_id": question_id})
    #handling 404 (no such object existing)
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/detail.html", {"question": question})

def results(request, question_id):
    return HttpResponse(f"You are looking at the results of question {question_id}")

def vote(request, question_id):
    return HttpResponse(f"You are voting on question {question_id}") #Possible error; testing