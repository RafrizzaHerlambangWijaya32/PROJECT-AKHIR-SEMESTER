from django.shortcuts import render, redirect, get_object_or_404
from .models import Antrian

# Variabel pengingat untuk mereset nomor antrean ke 1
RESET_NOMOR_FLAG = False

def monitor_view(request):
    global RESET_NOMOR_FLAG
    
    if request.method == "POST":
        input_nama = request.POST.get('nama_pelanggan')
        input_barang = request.POST.get('nama_barang')
        input_tanggal = request.POST.get('tanggal')

        if input_nama and input_barang and input_tanggal:
            
            # Logika Penomoran Cerdas
            if RESET_NOMOR_FLAG:
                nomor_baru = 1  # Kembali ke #001
                RESET_NOMOR_FLAG = False  # Matikan pengingat setelah dipakai
            else:
                last_item = Antrian.objects.order_by('-id').first()
                nomor_baru = (last_item.nomor_antrian + 1) if last_item else 1

            # Simpan data
            Antrian.objects.create(
                nomor_antrian=nomor_baru,
                nama_pelanggan=input_nama.strip(),
                nama_barang=input_barang.strip(),
                tanggal=input_tanggal
            )
        return redirect('monitor')

    data_antrian = Antrian.objects.exclude(status='Selesai').order_by('id')
    total_selesai = Antrian.objects.filter(status='Selesai').count()

    return render(request, 'antrian/index.html', {
        'data_antrian': data_antrian,
        'total_selesai': total_selesai
    })

def edit_view(request, item_id):
    item = get_object_or_404(Antrian, id=item_id)
    if request.method == "POST":
        item.nama_pelanggan = request.POST.get('nama_pelanggan').strip()
        item.nama_barang = request.POST.get('nama_barang').strip()
        item.tanggal = request.POST.get('tanggal')
        item.save()
        return redirect('monitor')
    return render(request, 'antrian/edit.html', {'item': item})

def selesai_view(request, item_id):
    item = get_object_or_404(Antrian, id=item_id)
    item.status = 'Selesai'
    item.save()
    return redirect('monitor')

def reset_selesai_view(request):
    Antrian.objects.filter(status='Selesai').delete()
    return redirect('monitor')

# FUNGSI BARU: Mengaktifkan reset nomor ke #001 untuk input berikutnya
def reset_nomor_view(request):
    global RESET_NOMOR_FLAG
    RESET_NOMOR_FLAG = True
    return redirect('monitor')