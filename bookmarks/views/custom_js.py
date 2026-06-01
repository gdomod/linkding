from django.http import HttpResponse


def custom_js(request):
    js = request.user_profile.custom_js
    response = HttpResponse(js, content_type="text/javascript")
    # Kein Cache-Control-Header — der MD5-Hash im URL-Parameter
    # dient als Cache-Busting (URL ändert sich bei JS-Änderung).
    return response
