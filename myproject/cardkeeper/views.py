from django.shortcuts import render, redirect
from .models import PG, Review, Menu, Complaint
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm




def home(request):
    pgs = PG.objects.all()
    return render(request, 'home.html', {'pgs': pgs})


def register(request):
    form = UserCreationForm()
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    return render(request, 'register.html', {'form': form})

@login_required
def pg_detail(request, id):
    pg = PG.objects.get(id=id)
    reviews = Review.objects.filter(pg=pg)
    menu = Menu.objects.filter(pg=pg).last()


    if request.method == 'POST':
        Review.objects.create(
        pg=pg,
        user=request.user,
        food_rating=request.POST['food'],
        hygiene_rating=request.POST['hygiene'],
        comment=request.POST['comment']
    )
        return redirect('pg_detail', id=id)


    return render(request, 'pg_detail.html', {
'pg': pg,
'reviews': reviews,
'menu': menu
})

@login_required
def complaint(request, id):
    pg = PG.objects.get(id=id)
    if request.method == 'POST':
        Complaint.objects.create(
          pg=pg,
          user=request.user,
          subject=request.POST['subject'],
          description=request.POST['description']
)
        return redirect('home')


    return render(request, 'complaint.html', {'pg': pg})