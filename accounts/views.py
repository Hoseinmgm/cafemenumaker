from django.shortcuts import render, redirect
from django.views.generic.edit import FormView
from django.urls import reverse_lazy
from .forms import UserRegistrationForm
from django.contrib.auth import login, logout
from .forms import UserLoginForm
from django.views import View
from django.views import generic
from posts.models import MenuItem, Cafe
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse


class UserRegisterView(FormView):
    template_name = 'accounts/register.html'
    form_class = UserRegistrationForm
    success_url = reverse_lazy('home')  # مسیر بعد از ثبت‌نام موفق

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)


class UserLoginView(FormView):
    template_name = 'accounts/login.html'
    form_class = UserLoginForm
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        login(self.request, form.user)
        return super().form_valid(form)


class UserLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('login')


class CreateCafe(LoginRequiredMixin, generic.CreateView):
    model = Cafe
    fields = ['title', 'address']
    template_name = 'accounts/Cafe_form.html'
    success_url = reverse_lazy('EditCafeList')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
    # def get_success_url(self):
    #     return reverse('EditCafeList', kwargs={'pk': self.object.address})

    # def get_queryset(self):
    #     cafe = get_object_or_404(Cafe, address= fields["address"]user=self.request.user)

class UpdateCafe(LoginRequiredMixin, generic.UpdateView):
    model = Cafe
    fields = ['title', 'address']
    success_url = reverse_lazy('')


class DeleteCafe(LoginRequiredMixin, generic.DeleteView):
    model = Cafe
    Fields = "__all__"
    success_url = reverse_lazy('')


class EditCafeList(LoginRequiredMixin, generic.ListView):
    model = Cafe

    def get_queryset(self):
        return Cafe.objects.filter(user=self.request.user)
    # def get_queryset(self):
    #     user_id = self.kwargs.get('pk')
    #     return Cafe.objects.filter(user_id=user_id)


class EditMenuItemList(LoginRequiredMixin, generic.ListView):
    model = MenuItem

    def get_queryset(self):
        address = self.kwargs.get('pk')
        cafe = get_object_or_404(Cafe, address=address, user=self.request.user)
        return MenuItem.objects.filter(cafe=cafe)

    # def get_queryset(self):
    #     address = self.kwargs.get('pk')
    #     cafe = Cafe.objects.get(address=address)
    #     return MenuItem.objects.filter(cafe=cafe)


class CreateMenuItem(LoginRequiredMixin, generic.CreateView):
    model = MenuItem
    Fields = "__all__"
    success_url = reverse_lazy('EditMenuItemList')


class UpdateMenuItem(LoginRequiredMixin, generic.UpdateView):
    model = MenuItem
    Fields = "__all__"
    success_url = reverse_lazy('EditMenuItemList')


class DeleteMenuItem(LoginRequiredMixin, generic.DeleteView):
    model = MenuItem
    Fields = "__all__"
    success_url = reverse_lazy('EditMenuItemList')
