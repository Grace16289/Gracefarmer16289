from django.shortcuts import render


def index(request):
    context_dict={"bd":"hoe,cuttlass,spade,wheelbarow"}
    return render(request,"farm/index.html",context=context_dict)


def about(request):
    context_dict={"bd":"visit our shop for all machinery "}
    return render(request,"farm/aboutx.html",context=context_dict)

def contact(request):
    context_dict={"bd":"visit our shop for all machinery "}
    return render(request,"farm/contact.html",context=context_dict)
