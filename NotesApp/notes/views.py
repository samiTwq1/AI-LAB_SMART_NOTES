from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .ai import ask_ai
from .forms import NoteForm
from .models import Note


def note_list(request):
    search_query = request.GET.get("q", "").strip()
    notes = Note.objects.order_by("-created_at")
    if search_query:
        notes = notes.filter(
            Q(title__icontains=search_query) | Q(body__icontains=search_query)
        )
    return render(
        request,
        "notes/note_list.html",
        {"notes": notes, "search_query": search_query},
    )


def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk)
    return render(request, "notes/note_detail.html", {"note": note})


def note_create(request):
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save()
            return redirect("note_detail", pk=note.pk)
    else:
        form = NoteForm()
    return render(request, "notes/note_form.html", {"form": form})


def note_edit(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect("note_detail", pk=note.pk)
    else:
        form = NoteForm(instance=note)
    return render(request, "notes/note_form.html", {"form": form})


def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        note.delete()
        return redirect("note_list")
    return render(request, "notes/note_confirm_delete.html", {"note": note})


@require_POST
def note_summarize(request, pk):
    note = get_object_or_404(Note, pk=pk)
    prompt = f"Summarize this note in 2 sentences.\n\nTitle: {note.title}\n\n{note.body}"
    note.summary = ask_ai(prompt)
    note.save()
    return redirect("note_detail", pk=note.pk)
