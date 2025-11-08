from django.shortcuts import render

  
def main_detail(request):
	return render(request,
		'main/base.html'
	)
