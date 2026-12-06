from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Route
from django.http import HttpResponse

# Create your views here.

def addView(request):
	if request.method == 'POST':
		givenroutename = request.POST.get('givenroutename')
		Route.objects.create(creator_id=request.user, routename=givenroutename)
	return redirect('/')

def homePageView(request):
	routes=Route.objects.all()[5:]
	return render(request, 'routes/index.html', {'routes': routes})