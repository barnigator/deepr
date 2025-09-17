from django.http import HttpResponse


def index(request):
    if request.GET:
        param = request.GET
        if not param.get('name'):
            return HttpResponse('Введите параметр "name="')
        elif not param.get('message'):
            return HttpResponse('Введите параметр "message="')
        else:
            p = 'Hello ' + param["name"] + '! ' + param["message"] + '!'
            return HttpResponse(p)
    return HttpResponse('Введите параметры "name=" и "message="')
