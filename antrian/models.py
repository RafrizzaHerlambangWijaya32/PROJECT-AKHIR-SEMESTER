from django.db import models
from django.utils import timezone

class Antrian(models.Model):
    STATUS_CHOICES = (
        ('Proses', 'Proses'),
        ('Selesai', 'Selesai'),
    )
    
    # FITUR BARU: Kolom khusus agar nomor bisa di-reset kapan saja tanpa hapus data
    nomor_antrian = models.IntegerField(default=1) 
    
    nama_pelanggan = models.CharField(max_length=255)
    nama_barang = models.CharField(max_length=255)
    tanggal = models.DateField(default=timezone.now)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Proses')

    def __str__(self):
        return f"#{self.nomor_antrian} - {self.nama_pelanggan} ({self.status})"