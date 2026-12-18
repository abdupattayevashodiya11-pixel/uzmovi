from django.shortcuts import render
from .models import Story, Main_banner, Movies, Violet, Yili
from django.shortcuts import render, get_object_or_404

def splash(request):
    return render(request, 'splash.html')

def home(request):
    story = Story.objects.all()
    rasm = Violet.objects.all()
    main_banner = Main_banner.objects.all()
    movies = Movies.objects.all()
    yillar = Yili.objects.all()

    return render(request, 'home.html', {
        'story': story,
        'main_banner': main_banner,
        'movies': movies,
        'rasm': rasm,
        'yillar': yillar
    })

def navigation(request):
    story = Story.objects.all()
    yillar = Yili.objects.all()

    return render(request, 'navigation.html', {
        'story': story,
        'yillar': yillar
    })
def detail_view(request, id):
    movies = Movies.objects.get(id=id)
    return render(request, "detail_view.html", {"movies": movies})

def violet(request):
    violet = Violet.objects.first()

    return render(request, "violet.html", {
        'violet': violet
    })


def filter_yil(request, yil_id):
    yil = Yili.objects.get(id=yil_id)
    kinolar = Movies.objects.filter(yili=yil)

    return render(request, 'home.html', {
        'kinolar': kinolar,
        'yillar': Yili.objects.all(),
    })


def filter_yil(request):
    yillar = Yili.objects.all()
    kinolar = Movies.objects.all()

    yil_id = request.GET.get('yil')

    if yil_id:
        kinolar = kinolar.filter(yili_id=yil_id)

    return render(request, 'home.html', {
        'yillar': yillar,
        'kinolar': kinolar,
    })