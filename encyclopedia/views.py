from django.shortcuts import redirect, render

from . import util

import random

from markdown2 import Markdown

from django.utils.safestring import mark_safe


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries(),
        "search_results":False
    })

def entry(request, title):
    content= util.get_entry(title)
    if content is None:
        return render(request,"encyclopedia/error.html",{
            "Message":"Error Page Not Found!"
        })

    markdowner= Markdown()
    html_content=mark_safe(markdowner.convert(content))
    return render(request, "encyclopedia/entry.html", {
        "entry": html_content,
        "title": title
    })

def search(request):
    query = request.GET.get("q","").strip()
    if not query:
        return redirect("index")
    content = util.get_entry(query)
    if content:
        return redirect("entry", title=query)
    
    entries=util.list_entries()
    matches=[entry for entry in entries if query.lower() in entry.lower()]
    return render(request,"encyclopedia/index.html",{
        "entries":matches,
        "search_results":True
    })
    
def create(request):
    if request.method=="POST":
        title=request.POST.get("title","").strip()
        content=request.POST.get("content","").strip()
        if not title or not content:
            return render(request, "encyclopedia/error.html",{
                "Message":"Title or Content cannot be empty!"
            })
        if util.get_entry(title) is not None:
            return render(request, "encyclopedia/error.html",{
                "Message":"Page Already Exist!"
            })
        util.save_entry(title,content)
        return redirect("entry",title=title)

    return render(request, "encyclopedia/create.html")

def edit(request,title):

    if request.method=="POST":
        content=request.POST.get("content","").strip()
        if not content:
            return render(request,"encyclopedia/error.html",{
                "Message":"Content cannot be empty!"
            })

        util.save_entry(title,content)
        return redirect("entry", title=title)



    content=util.get_entry(title)
    return render(request,"encyclopedia/edit.html",{
        "content":content,
        "title": title
    })
    
def random_page(request):

    entries=util.list_entries()

    title=random.choice(entries)

    return redirect("entry", title=title)