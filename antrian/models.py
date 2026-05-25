from django.db import models
from django.utils import timezone

class Antrian(models.Model):
    nama_pelanggan = models.CharField(max_length=255)
    detail_barang = models.CharField(max_length=255)
    tanggal_ambil = models.DateField()

    def __str__(self):
        return f"{self.nama_pelanggan} - {self.detail_barang}"

class RiwayatAntrian(models.Model):
    nama_pelanggan = models.CharField(max_length=255)
    barang = models.CharField(max_length=255)
    tanggal_pengambilan = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.nama_pelanggan} (Selesai)"