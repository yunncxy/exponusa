from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('pariwisata-alam/', views.pariwisata_alam, name='pariwisata_alam'),
    path('gunung/', views.gunung, name='gunung'),
    path('pantai/', views.pantai, name='pantai'),
    path('hutan/', views.hutan, name='hutan'),
    path('air-terjun/', views.air_terjun, name='air_terjun'),
    path('pariwisata-budaya/', views.pariwisata_budaya, name='pariwisata_budaya'),
    path('peninggalan-sejarah/', views.peninggalan_sejarah, name='peninggalan_sejarah'),
    path('seni_pertunjukkan/', views.seni_pertunjukan, name='seni_pertunjukan'),
    path('kuliner_tradisional/', views.kuliner_tradisional, name='kuliner_tradisional'),
    path('kerajinan_tangan/', views.kerajinan_tangan, name='kerajinan_tangan'),
    path('pariwisata-petualangan/', views.pariwisata_petualangan, name='pariwisata_petualangan'),
    path('wisata-pegunungan/', views.wisata_pegunungan, name='wisata_pegunungan'),
    path('wisata-air/', views.wisata_air, name='wisata_air'),
    path('wisata-udara/', views.wisata_udara, name='wisata_udara'),
    path('wisata-hutan/', views.wisata_hutan, name='wisata_hutan'),
]



