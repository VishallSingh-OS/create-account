from django.shortcuts import render, redirect, HttpResponse
from user.forms import ProfileForm





def create_profile(request):
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES)  
        if form.is_valid():
            profile = form.save(commit=False)

            

            profile.save()
            return redirect("profile_success")  
    else:
        form = ProfileForm()

    return render(request, "user/home.html", {"form": form})


def profile_success(request):
    return HttpResponse("<h1>success</h1>")

