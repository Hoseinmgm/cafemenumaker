from django.shortcuts import render
from .models import Cafe, MenuItem
from django.views import generic
from django.shortcuts import get_object_or_404


class SexyMenu(generic.ListView):
    model = MenuItem
    template_name = 'menuitem_list.html'

    def get_queryset(self):
        # Get cafe address from subdomain if available, else from URL kwargs
        address = getattr(self.request, 'subdomain', None)
        if not address:
            address = self.kwargs.get('pk')
        cafe = get_object_or_404(Cafe, address=address)
        return MenuItem.objects.filter(cafe=cafe)
