from django.shortcuts import render
from django.core.files.storage import FileSystemStorage

def upload_view(request):
    message = ""

    if request.method == "POST" and request.FILES.get("file"):
        uploaded_file = request.FILES["file"]

        fs = FileSystemStorage()
        fs.save(uploaded_file.name, uploaded_file)   # save to media folder

        message = "File uploaded and stored locally successfully!"

    return render(request, "upload.html", {"message": message})
from django.shortcuts import render, redirect
from .models import UploadedFile
from django.contrib import messages

def upload_view(request):
    if request.method == "POST" and request.FILES.get("file"):

        uploaded_file = request.FILES["file"]

        # Save using model → correct folder automatically
        obj = UploadedFile(file=uploaded_file)
        obj.save()

        messages.success(request, "File uploaded and stored locally successfully!")

        return redirect("upload")

    return render(request, "upload.html")
