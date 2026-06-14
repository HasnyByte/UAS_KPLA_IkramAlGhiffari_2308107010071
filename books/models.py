from django.db import models

class Book(models.Model):
    judul      = models.CharField(max_length=200)
    pengarang  = models.CharField(max_length=100)
    tahun      = models.IntegerField()
    stok       = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.judul

    def to_dict(self):
        return {
            'id':         self.id,
            'judul':      self.judul,
            'pengarang':  self.pengarang,
            'tahun':      self.tahun,
            'stok':       self.stok,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S'),
        }
