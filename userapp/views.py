from django.shortcuts import render
from django.core.paginator import Paginator
from django.http import HttpResponseForbidden
from website.models import Publication
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

class UserRegisterView(CreateView):
    form_class=UserCreationForm
    template_name="userapp/register.html"
    success_url=reverse_lazy("custom_login")

# Create your views here.
@login_required
@user_passes_test(lambda u: u.is_superuser)
def admin_dashboard(request):
    publications = Publication.objects.all()
    paginator = Paginator(publications, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(
        request,
        "userapp/admin_dashboard.html",
        {"page_obj": page_obj, "publications": page_obj.object_list},
    )

def custom_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.is_superuser or user.is_staff:
                return redirect("admin_dashboard")
            else:
                return redirect("index")

        return render(
            request,
            "userapp/login.html",
            {"error": "Incorrect username or password."},
        )

    return render(request, "userapp/login.html")

@login_required
@user_passes_test(lambda u: u.is_superuser)
def publication_create(request):
    if request.method =="POST":
        writer=request.POST.get("writer")
        title=request.POST.get("title")
        publisher=request.POST.get("publisher")
        year=request.POST.get("year")
        Publication.objects.create(writer=writer, title=title, publisher=publisher, year=year)
        return redirect("admin_dashboard")
    return render(request, "userapp/publication_form.html")

@login_required
@user_passes_test(lambda u: u.is_superuser)
def publication_delete(request, pk):
    publication=get_object_or_404(Publication, pk=pk)
    publication.delete()
    return redirect("admin_dashboard")


@login_required
@user_passes_test(lambda u: u.is_superuser)
def publication_update(request, pk):
    publication=get_object_or_404(Publication, pk=pk)
    if request.method =="POST":
        publication.writer=request.POST.get("writer")
        publication.title=request.POST.get("title")
        publication.publisher=request.POST.get("publisher")
        publication.year=request.POST.get("year")
        publication.save()
        return redirect("admin_dashboard")
    return render(request, "userapp/publication_form.html", {"publication": publication})



