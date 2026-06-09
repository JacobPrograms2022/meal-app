from django.shortcuts import render

def home_page(request):
	context = {}
	return render(request, "meals/home.html", context=context)