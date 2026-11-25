from django.shortcuts import render

# Create your views here.
from .models import User

def profile_detail(request, username):
	user = User.objects.filter(username=username).first()
	
	context = {'user':user}
	return render(request, 'users/profile.html', context)