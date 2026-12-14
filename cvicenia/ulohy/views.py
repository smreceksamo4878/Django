from django.shortcuts import render, HttpResponse

def ahoj(request):
    return HttpResponse("ahoj bruno")

def rozvrh(request):
    hodiny = [
        {"cislo": 1, "predmet": "PI1"},
        {"cislo": 2, "predmet": "PI1"},
        {"cislo": 3, "predmet": "MAT"},
        {"cislo": 4, "predmet": "PRX"},
        {"cislo": 5, "predmet": "PRX"},
        {"cislo": 6, "predmet": "ANJ"},
    ]
    return render(request, "ulohy/rozvrh.html", {"den": "po", "hodiny": hodiny})

def pozdrav(request):
    meno = request.GET.get("meno", "") #.get najde a vrati hodnotu prvku indexom meno, ako ho nenajde tak vlozi prazny
    return render(request, "ulohy/pozdrav.html", {"meno": meno})

def sucet(request):
    ans = None
    if request.method == "POST":
        num1 = request.POST["num1"]
        num2 = request.POST["num2"]
        ans = int(num1) + int(num2)
    return render(request, "ulohy/sucet.html", {"ans": ans})

def kalkulacka(request):
    ans = None
    error = None

    if request.method == "POST":
        num1_raw = request.POST.get("num1", "").strip()
        num2_raw = request.POST.get("num2", "").strip()
        znak = request.POST.get("znak", "").strip()

        if not num1_raw or not num2_raw:
            error = "Zadajte obe čísla."
        else:
            try:
                num1 = float(num1_raw)
                num2 = float(num2_raw)

                if znak in ["/", "%", "//"] and num2 == 0:
                    error = "Nulou nie je možné deliť."
                elif znak == "+":
                    ans = num1 + num2
                elif znak == "-":
                    ans = num1 - num2
                elif znak == "*":
                    ans = num1 * num2
                elif znak == "/":
                    ans = num1 / num2
                elif znak == "%":
                    ans = num1 % num2
                elif znak == "//":
                    ans = num1 // num2
                else:
                    error = "Neplatný matematický operátor."

                if ans is not None and ans.is_integer():
                    ans = int(ans)

            except ValueError:
                error = "Zadané hodnoty musia byť platné čísla."

    return render(request, "ulohy/kalkulacka.html", {"ans": ans, "error": error,})

def obdlznik(request): 
    obsah = None 
    obvod = None
    if request.method == "POST":
        num1 = float(request.POST["num1"])
        num2 = float(request.POST["num2"])

        obsah = round(num1 * num2, 2)
        obvod = round(2*(num1 + num2), 2)

    return render(request, "ulohy/obdlznik.html", {"obsah": obsah, "obvod": obvod})

def index(request):
    return render(request, "ulohy/index.html")

def bmi(request):
    bmi = None 
    stav = None
    if request.method == "POST":
        hei = float(request.POST["hei"])
        wei = float(request.POST["wei"])

        bmi = round(wei / ((hei/100) ** 2), 2)

        if bmi < 18.5:
            stav = "podvaha"
        elif bmi <= 24.9:
            stav = "normalna hmotnost"
        elif bmi <= 29.9:
            stav = "nadvaha"
        elif bmi <= 34.9:
            stav = "obezita 1. stupna"
        elif bmi <= 39.9:
            stav = "obezita 2. stupna"
        else:
            stav = "obezita 3. stupna"


    return render(request, "ulohy/bmi.html", {"bmi": bmi, "stav": stav})
