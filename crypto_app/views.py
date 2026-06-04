from django.shortcuts import render
from django.http import JsonResponse
from datetime import datetime
import requests

def home(request):

    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana,dogecoin&vs_currencies=usd"
    response = requests.get(url)

    data = response.json()

    context = {
        "data": data,
        "updated_time": datetime.now()
    }

    return render(request, "home.html", context)



def get_prices(request):

    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"

    response = requests.get(url)

    return JsonResponse(response.json())