from django.views.generic import ListView
from .models import Exercise
from django.shortcuts import render, get_object_or_404, redirect
from .forms import ExerciseForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from rest_framework import viewsets
from .serializers import ExerciseSerializer

@login_required
def exercises(request):
    exercises = Exercise.objects.select_related('category').all()
    context = {"exercises": exercises}
    return render(request, "fitness/exercises.html", context)


class ExerciseListView(LoginRequiredMixin, ListView):
    model = Exercise
    template_name = 'fitness/exercises.html'
    context_object_name = 'exercises'
    queryset = Exercise.objects.select_related('category')


def exercise_detail(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk)
    context = {'exercise': exercise}
    return render(request, 'fitness/detail.html', context)



def exercise_create(request):
    if request.method == 'POST':
        form = ExerciseForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('exercises')

    else:
        form = ExerciseForm()

    return render(request, 'fitness/exercise_form.html', {'form': form})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('exercises')
    else:
        form = UserCreationForm()

    return render(request, 'fitness/register.html', {'form': form})

class ExerciseViewSet(viewsets.ModelViewSet):
    queryset = Exercise.objects.all()
    serializer_class = ExerciseSerializer