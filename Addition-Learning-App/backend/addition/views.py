from django.shortcuts import render
from django.http import JsonResponse

def index(request):
    result = None
    a = b = ''
    if request.method == 'POST':
        try:
            a = request.POST.get('a', '0')
            b = request.POST.get('b', '0')
            result = float(a) + float(b)
        except Exception:
            result = 'invalid input'
    return render(request, 'addition/index.html', {'result': result, 'a': a, 'b': b})

def api_add(request):
    try:
        a = float(request.GET.get('a', 0))
        b = float(request.GET.get('b', 0))
        return JsonResponse({'a': a, 'b': b, 'sum': a + b})
    except Exception as e:
        return JsonResponse({'error': 'invalid input', 'details': str(e)}, status=400)
