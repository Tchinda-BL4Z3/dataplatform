from django.db import models
from django.contrib.auth.models import User

class DataFile(models.Model):
    # On lie le fichier à un utilisateur. 
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True) 
    file = models.FileField(upload_to='csv_uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Fichier de {self.user.username if self.user else 'Inconnu'} - {self.uploaded_at}"