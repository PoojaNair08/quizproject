from django.shortcuts import render
from .models import Question

def quiz(request):
    questions = Question.objects.all()

    if request.method == "POST":
        score = 0

        for q in questions:
            selected = request.POST.get(str(q.id))
            if selected == q.correct_answer:
                score += 1

        return render(request, "result.html", {"score": score, "total": questions.count()})

    return render(request, "quiz.html", {"questions": questions})