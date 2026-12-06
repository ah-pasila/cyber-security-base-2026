from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Route

# Create your views here.

def homePageView(request):
	return render(request, 'routes/index.html')


#def routeinfo(request, id):
#    route = get_object_or_404(Route, pk=id)
#    return render(request, "routes/route_description.html", {"route": route})

#
#
#def index(request):
#  route_list = Route.objects.order_by("route_name")[:5]
#   context = {"route_list": route_list}
#   return render(request, "routes/index.html", context)
#
#