from django.shortcuts import render


def login_test(request):
    return render(request, "layouts/base_auth.html")
