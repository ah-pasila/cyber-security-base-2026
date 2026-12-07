from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Route
from django.http import HttpResponse

# Create your views here.

@login_required
def addView(request):
	if request.method == 'POST' and request.session._session:
		givenroutename = request.POST.get('givenroutename')
		givendescription = request.POST.get('givendescription')
		givenlength = request.POST.get('givenlength')
		Route.objects.create(creator_id=request.user, routename=givenroutename, routedescription=givendescription, routelength=givenlength)
		return redirect('/')
	else:
		return redirect('/')

@login_required
def homePageView(request):
	routes=Route.objects.all()
	routecount = routes.count()
	return render(request, 'routes/index.html', {'routes': routes, 'routecount': routecount})

@login_required
def routeInfoView(request):
	routes = Route.objects.all()
	return render(request, 'routes/routeinfo.html', {"routes": routes})