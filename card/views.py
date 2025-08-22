from django.shortcuts import render

def home(request):
    user_info = {
        "name": "Nila Ramamoorthy",
        "title": "Full Stack Developer",
        "email": "nila@example.com",
        "phone": "+971 123 4567",
        "linkedin": "https://www.linkedin.com/in/nila",
        "github": "https://github.com/nila",
    }
    return render(request, "card/home.html", {"user": user_info})
