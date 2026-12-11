from django.shortcuts import render, redirect, get_object_or_404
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
#	routes=Route.objects.all().order_by('routename').values()
#	routecount = routes.count()
	routes = Route.objects.raw("SELECT * FROM routes_route ORDER BY routename")
	routecount = len(routes)
	user=request.user
	return render(request, 'routes/index.html', {'routes': routes, 'routecount': routecount, 'user': user})
	
@login_required
def routeInfoView(request, id):
	route = get_object_or_404(Route, id=id)
	return render(request, 'routes/routeinfo.html', {'route':route})

@login_required
def routeDeleteView(request, id):
	route = get_object_or_404(Route, id=id)
#	r = Route.objects.get(pk=id)
	if request.method == 'POST':# and request.user.is_authenticated and r.creator_id == request.user:
		route.delete()
		return redirect('/')
#	else:
#		return redirect('/')
	return render(request, 'routes/routedelete.html', {'route': route})