from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def pariwisata_alam(request):
    return render(request, 'pariwisata_alam.html')

def gunung(request):
    return render(request, 'gunung.html')

def pantai(request):
    return render(request, 'pantai.html')

def hutan(request):
    return render(request, 'hutan.html')

def air_terjun(request):
    return render(request, 'air_terjun.html')

def pariwisata_budaya(request):
    return render(request, 'pariwisata_budaya.html')

def peninggalan_sejarah(request):
    return render(request, 'peninggalan_sejarah.html')

def seni_pertunjukan(request):
    return render(request, 'seni_pertunjukan.html')

def kuliner_tradisional(request):
    return render(request, 'kuliner_tradisional.html')

def kerajinan_tangan(request):
    return render(request, 'kerajinan_tangan.html')

def pariwisata_petualangan(request):
    return render(request, 'pariwisata_petualangan.html')

def wisata_pegunungan(request):
    return render(request, 'wisata_pegunungan.html')

def wisata_air(request):
    return render(request, 'wisata_air.html')

def wisata_udara(request):
    return render(request, 'wisata_udara.html')

def wisata_hutan(request):
    return render(request, 'wisata_hutan.html')