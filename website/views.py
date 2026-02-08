from django.shortcuts import render, redirect
from .models import Publication
from django.core.paginator import Paginator
from django.http import HttpResponse
from .forms import CommentForm
from django.contrib.auth.decorators import login_required
from .models import Comment
from .forms import CommentForm

# Create your views here.
def introduction_page(request):
    return render(request, 'website/index.html')

def whatisit_page(request):
    return render(request, 'website/whatisit.html')

def necropolis_page(request):
    return render(request, 'website/necropolis.html')

def history_page(request):
    return render(request, 'website/history.html')

def publications_page(request):
    publications=Publication.objects.all()
    paginator=Paginator(publications, 10)
    page_number=request.GET.get("page")
    page_obj=paginator.get_page(page_number)
    return render(request, 'website/publications.html', {'page_obj': page_obj, 'publications': page_obj.object_list},)



@login_required
def comments_page(request):
    # Kommentbeküldés kezelése
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.save()
            return redirect('comments_page')
    else:
        form = CommentForm()

    # Kommentek lekérése
    comments = Comment.objects.all().order_by('-created_at')

    return render(request, 'website/comments_page.html', {
        'form': form,
        'comments': comments
    })







