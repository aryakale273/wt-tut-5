from django.http import HttpResponse

def set_preference(request):
    response = HttpResponse("<h2>Preference Saved!</h2>")
    response.set_cookie('theme', 'dark')
    return response

def get_preference(request):
    theme = request.COOKIES.get('theme', 'Not Set')
    return HttpResponse(f"<h2>Your theme is {theme}</h2>")
