from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
from .forms import TicketFilterForm, TicketForm
from .models import Ticket

@require_http_methods(['GET'])
def ticket_list(request):
    filter_form = TicketFilterForm(request.GET)
    tickets = Ticket.objects.all()
    if filter_form.is_valid():
        query = filter_form.cleaned_data['q']
        status = filter_form.cleaned_data['status']
        if query:
            tickets = tickets.filter(Q(title__icontains=query) | Q(equipment__icontains=query) | Q(description__icontains=query))
        if status:
            tickets = tickets.filter(status=status)
    else:
        tickets = tickets.none()
    paginator = Paginator(tickets, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    query_params = request.GET.copy()
    query_params.pop('page', None)
    return render(request, 'tickets/list.html', {
        'filter_form': filter_form, 'page_obj': page_obj,
        'query_string': query_params.urlencode(), 'total_count': paginator.count,
    })

@require_http_methods(['GET', 'POST'])
def ticket_create(request):
    form = TicketForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        ticket = form.save()
        messages.success(request, f'Заявка № {ticket.pk} создана.')
        return redirect('tickets:list')
    return render(request, 'tickets/form.html', {'form': form})
