from django.shortcuts import render,HttpResponse
# Create your views here.
def index(request):
    return render(request,"main.html")

def hong(request):
    return HttpResponse("this hong")   

def asset (request,asset_id):
    res ="this asset" + str(asset_id)
    return HttpResponse(res)
