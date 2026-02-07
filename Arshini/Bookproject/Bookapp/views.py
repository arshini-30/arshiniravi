from django.shortcuts import render, redirect
# from django.shortcuts import render
from . import dbcon

def add(request):
    return render(request, 'add.html')


def addsave(request):
    name = request.GET["name"]
    bookid = request.GET["bookid"]
    author = request.GET["author"]
    price = request.GET["price"]
    d = {
        'name': name,
        'bookid': bookid,
        'author': author,
        'price': price
    }
    dbcon.col.insert_one(d)
    return redirect('listdata')


def listdata(request):
    books = list(dbcon.col.find({"bookid": {"$exists": 1}}))
    return render(request, 'list.html', {'var': books})
def edit(request, bookid):
    entry = dbcon.col.find_one({"bookid": bookid})
    if request.method == "POST":
        name = request.POST["name"]
        bookid = request.POST["bookid"]
        author = request.POST["author"]
        price = request.POST["price"]
        dbcon.col.update_one({"bookid": bookid},
                             {"$set": {"name": name,
                                       "author": author,
                                       "price": price}})
        return redirect('listdata')
    return render(request, 'edit.html', {"entry": entry})

def delete(request, bookid):
    dbcon.col.delete_one({"bookid": bookid})
    return redirect('listdata')


