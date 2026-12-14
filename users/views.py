from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm 
from django.contrib.auth.models import User
from users.models import CustomUser
from users.forms import CustomRegisterForm, CustomAuthForm

from django.views import generic

#логика автолризации на CBV
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin

class RegisterView(generic.CreateView):
    template_name = 'register.html'
    form_class = CustomRegisterForm
    success_url = '/login/'

    def form_valid(self, form):
        return super(RegisterView, self).form_valid(form=form)





# def register_view(request):
#     if request.method == "POST":
#         user_form = CustomAuthForm(request.POST, request.FILES)
#         if user_form.is_valid():
#             user_form.save()
#             return redirect('/login/')
#     else:
#         user_form = CustomAuthForm()
#     return render(request, 'register.html', {'form': user_form})

class AuthloginView(LoginView):
    template_name = 'login.html'
    form_class = CustomAuthForm

    def get_success_url(self):
        return reverse_lazy('profile')

    



# def auth_login_view(request):
#     if request.method == "POST":
#         user_form = AuthenticationForm(data=request.POST)
#         if user_form.is_valid():
#             user = user_form.get_user()
#             login(request, user)
#             return redirect('/profile/')
#     else:
#         user_form = AuthenticationForm()
#     return render(request, 'login.html', {'form': user_form})


class AuthLogoutView(LogoutView):
    next_page = '/login/'


# def auth_logout_view(request):
#     logout(request)
#     return redirect('/login/')


# class ProfileView(LoginRequiredMixin, generic.DetailView):
#     model = CustomUser
#     template_name = 'profile.html'
#     context_object_name = 'user'
#     login_url = '/login/'

#     def get_object(self, queryset = None):
#         return self.request.user


def profile_view(request):
    if not request.user.is_authenticated:
        return('/login/')
    user = CustomUser.objects.get(id=request.user.id)
    return render(request, 'profile.html', {'user': user})

