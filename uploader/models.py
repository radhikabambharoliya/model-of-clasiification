from django.db import models
import os

def custom_upload_path(instance, filename):
    ext = filename.split(".")[-1].lower()

    if ext == "pdf":
        folder = "pdf"
    elif ext == "docx":
        folder = "doc"
    elif ext in ["jpg", "jpeg", "png"]:
        folder = "image"
    else:
        folder = "other"

    return os.path.join(folder, filename)

class UploadedFile(models.Model):
    file = models.FileField(upload_to=custom_upload_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name
