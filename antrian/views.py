from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Antrian, RiwayatAntrian

def index(request):
    if request.method == "POST":
        nama = request.POST.get('nama')
        barang = request.POST.get('barang')
        tanggal = request.POST.get('tanggal')
        
        Antrian.objects.create(
            nama_pelanggan=nama,
            detail_barang=barang,
            tanggal_ambil=tanggal
        )
        return redirect('index')

    antrian_aktif = Antrian.objects.all().order_by('tanggal_ambil')
    semua_riwayat = RiwayatAntrian.objects.all().order_by('-tanggal_pengambilan')
    
    context = {
        'antrian_aktif': antrian_aktif,
        'semua_riwayat': semua_riwayat,
        'aktif_count': antrian_aktif.count(),
        'now': timezone.now(),
    }
    return render(request, 'antrian/index.html', context)

def ambil_barang(request, pk):
    item = get_object_or_404(Antrian, pk=pk)
    RiwayatAntrian.objects.create(
        nama_pelanggan=item.nama_pelanggan,
        barang=item.detail_barang,
        tanggal_pengambilan=timezone.now()
    )
    item.delete()
    return redirect('index')

def hapus_riwayat(request, pk):
    item = get_object_or_404(RiwayatAntrian, pk=pk)
    item.delete()
    return redirect('index')

def edit_antrian(request, pk):
    item = get_object_or_404(Antrian, pk=pk)
    if request.method == "POST":
        item.nama_pelanggan = request.POST.get('nama')
        item.detail_barang = request.POST.get('barang')
        item.tanggal_ambil = request.POST.get('tanggal')
        item.save()
        return redirect('index')
        
    context = {'item': item}
    return render(request, 'antrian/edit.html', context)