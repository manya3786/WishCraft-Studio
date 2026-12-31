from io import BytesIO
from django.http import FileResponse, Http404
import qrcode
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.files.base import ContentFile
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from .forms import GreetingForm, MemoryForm
from .models import Greeting, Memory

@login_required
def home(request):
    return render(request, "greetings/home.html", {"greetings": Greeting.objects.order_by("-created_at")})

@login_required
def create_greeting(request):
    if request.method == "POST":
        form = GreetingForm(request.POST, request.FILES)
        if form.is_valid():
            greeting = form.save()
            for upload in request.FILES.getlist("memory_files"):
                Memory.objects.create(greeting=greeting, file=upload)
            url = request.build_absolute_uri(reverse("public_greeting", args=[greeting.slug]))
            image = qrcode.make(url)
            buffer = BytesIO()
            image.save(buffer, format="PNG")
            greeting.qr_code.save(f"{greeting.slug}.png", ContentFile(buffer.getvalue()), save=True)
            messages.success(request, "Your greeting has been created.")
            return redirect("greeting_detail", slug=greeting.slug)
    else:
        form = GreetingForm()
    return render(request, "greetings/create.html", {"form": form})

@login_required
def greeting_detail(request, slug):
    greeting = get_object_or_404(Greeting, slug=slug)
    if request.method == "POST" and request.POST.get("action") == "set_password":
        new_password = request.POST.get("access_password", "")
        if len(new_password) < 4:
            messages.error(request, "Password must contain at least 4 characters.")
        else:
            greeting.set_access_password(new_password)
            greeting.save(update_fields=["password_hash"])
            messages.success(request, "Greeting password updated.")
        return redirect("greeting_detail", slug=slug)
    if request.method == "POST":
        form = MemoryForm(request.POST, request.FILES)
        if form.is_valid():
            memory = form.save(commit=False)
            memory.greeting = greeting
            memory.save()
            return redirect("greeting_detail", slug=slug)
    else:
        form = MemoryForm()
    public_url = request.build_absolute_uri(reverse("public_greeting", args=[slug]))
    return render(request, "greetings/detail.html", {"greeting": greeting, "form": form, "public_url": public_url})

def public_greeting(request, slug):
    greeting = get_object_or_404(Greeting, slug=slug)
    unlocked_key = f"greeting_unlocked_{greeting.pk}"
    if greeting.is_password_protected and not request.session.get(unlocked_key):
        error = False
        if request.method == "POST":
            password = request.POST.get("access_password", "")
            if greeting.check_access_password(password):
                request.session[unlocked_key] = True
                return redirect("public_greeting", slug=slug)
            error = True
        return render(request, "greetings/password.html", {"greeting": greeting, "error": error})
    return render(request, "greetings/public.html", {"greeting": greeting})


def protected_memory_file(request, slug, memory_id):
    greeting = get_object_or_404(Greeting, slug=slug)
    unlocked_key = f"greeting_unlocked_{greeting.pk}"
    if greeting.is_password_protected and not request.session.get(unlocked_key):
        return redirect("public_greeting", slug=slug)
    memory = get_object_or_404(Memory, pk=memory_id, greeting=greeting)
    try:
        memory.file.open("rb")
        return FileResponse(memory.file, as_attachment=False)
    except (FileNotFoundError, OSError):
        raise Http404("File not found")

def protected_music_file(request, slug):
    greeting = get_object_or_404(Greeting, slug=slug)
    unlocked_key = f"greeting_unlocked_{greeting.pk}"
    if greeting.is_password_protected and not request.session.get(unlocked_key):
        return redirect("public_greeting", slug=slug)
    if not greeting.music:
        raise Http404("Music not found")
    try:
        greeting.music.open("rb")
        return FileResponse(greeting.music, as_attachment=False)
    except (FileNotFoundError, OSError):
        raise Http404("File not found")
