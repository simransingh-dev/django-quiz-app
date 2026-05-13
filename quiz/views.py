from django.shortcuts import render
from .models import Question


def home(request):
    return render(request, 'quiz/home.html')



def quiz_view(request):
    questions = Question.objects.all()

    if request.method == 'POST':
        score = 0
        total = questions.count()

        for question in questions:
            selected = request.POST.get(str(question.id))

            if selected == question.answer:
                score += 1

        context = {
            'score': score,
            'total': total,
        }

        return render(request, 'quiz/result.html', context)

    context = {
        'questions': questions,
    }

    return render(request, 'quiz/quiz.html', context)