
from django.shortcuts import render, get_object_or_404, redirect
from .models import Page
from django.contrib.auth.decorators import login_required
from .forms import PageForm

def home(request):
    return render(request, 'about.html')

def page_list(request):
    pages = Page.objects.all()
    return render(request, 'pages/page_list.html', {'pages': pages})

def page_detail(request, pk):
    page = get_object_or_404(Page, pk=pk)
    return render(request, 'pages/page_detail.html', {'page': page})

@login_required
def page_create(request):
    form = PageForm(request.POST or None)
    if form.is_valid():
        page = form.save(commit=False)
        page.author = request.user
        page.save()
        return redirect('pages')
    return render(request, 'pages/form.html', {'form': form})

@login_required
def page_edit(request, pk):
    page = get_object_or_404(Page, pk=pk)
    form = PageForm(request.POST or None, instance=page)
    if form.is_valid():
        form.save()
        return redirect('pages')
    return render(request, 'pages/form.html', {'form': form})

@login_required
def page_delete(request, pk):
    page = get_object_or_404(Page, pk=pk)
    page.delete()
    return redirect('pages')
