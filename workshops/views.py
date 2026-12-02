from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import WorkshopForm
from .models import Workshop


def home(request):
    """Home page: a few upcoming workshops."""
    upcoming = Workshop.objects.filter(end_date__gte=timezone.now())[:3]
    context = {'upcoming': upcoming, 'total': Workshop.objects.count()}
    return render(request, 'home.html', context)


def workshop_list(request):
    """READ: the catalog, 5 workshops per page, with a simple search box."""
    workshops = Workshop.objects.all()

    q = request.GET.get('q', '').strip()
    if q:
        workshops = workshops.filter(Q(title__icontains=q) | Q(speaker_name__icontains=q))

    paginator = Paginator(workshops, 5)          # 5 records per page
    page_number = request.GET.get('page', 1)
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:                     # e.g. ?page=abc
        page_obj = paginator.page(1)
    except EmptyPage:                            # e.g. ?page=999
        messages.warning(request, 'That page does not exist. Showing the last page.')
        page_obj = paginator.page(paginator.num_pages)

    return render(request, 'workshop_list.html', {'page_obj': page_obj, 'q': q})


def workshop_detail(request, pk):
    """READ: one workshop."""
    workshop = get_object_or_404(Workshop, pk=pk)
    can_edit = request.user.is_authenticated and (
        workshop.created_by == request.user or request.user.is_staff)
    return render(request, 'workshop_detail.html', {'workshop': workshop, 'can_edit': can_edit})


@login_required
def workshop_create(request):
    """CREATE a new workshop."""
    if request.method == 'POST':
        form = WorkshopForm(request.POST)
        if form.is_valid():
            workshop = form.save(commit=False)   # don't save yet...
            workshop.created_by = request.user   # ...add the logged-in user first
            workshop.save()
            messages.success(request, 'Workshop created.')
            return redirect('workshop_detail', pk=workshop.pk)
    else:
        form = WorkshopForm()
    context = {'form': form, 'page_title': 'Propose a workshop', 'is_new': True}
    return render(request, 'workshop_form.html', context)


@login_required
def workshop_update(request, pk):
    """UPDATE an existing workshop (only its owner or staff)."""
    workshop = get_object_or_404(Workshop, pk=pk)
    if workshop.created_by != request.user and not request.user.is_staff:
        messages.error(request, 'You can only edit your own workshops.')
        return redirect('workshop_detail', pk=pk)

    if request.method == 'POST':
        form = WorkshopForm(request.POST, instance=workshop)
        if form.is_valid():
            form.save()
            messages.success(request, 'Workshop updated.')
            return redirect('workshop_detail', pk=pk)
    else:
        form = WorkshopForm(instance=workshop)
    context = {'form': form, 'page_title': 'Edit workshop', 'is_new': False}
    return render(request, 'workshop_form.html', context)


@login_required
def workshop_delete(request, pk):
    """DELETE a workshop after asking for confirmation."""
    workshop = get_object_or_404(Workshop, pk=pk)
    if workshop.created_by != request.user and not request.user.is_staff:
        messages.error(request, 'You can only delete your own workshops.')
        return redirect('workshop_detail', pk=pk)

    if request.method == 'POST':
        workshop.delete()
        messages.success(request, 'Workshop deleted.')
        return redirect('workshop_list')
    return render(request, 'workshop_confirm_delete.html', {'workshop': workshop})
