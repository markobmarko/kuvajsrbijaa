import random
import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Povezivanje foldera za statičke fajlove (CSS i slike)
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Baza recepata
RECEPTI = [
    {"ime": "Jaja sa slaninom", "slika": "jaja.png", "vreme": "10 min", "tezina": "Početnik", "sastojci": ["3 sveža jaja", "100g dimljene slanine", "prstohvat soli", "malo bibera"], "priprema": "Zagrejte tiganj, propržite slaninu dok ne postane hrskava. Razbijte jaja preko slanine, posolite i pržite do željene čvrstine."},
    {"ime": "Pasta Karbonara", "slika": "karbonara.png", "vreme": "25 min", "tezina": "Srednje", "sastojci": ["200g špageta", "100g pančete", "2 jaja", "50g parmezana"], "priprema": "Skuvajte špagete. Propržite pančetu. Umutite jaja, sir i biber. Sjedinite špagete, pančetu i smesu od jaja van vatre."},
    {"ime": "Musaka", "slika": "musaka.png", "vreme": "60 min", "tezina": "Srednje", "sastojci": ["800g krompira", "500g mlevenog mesa", "3 jaja", "200ml mleka"], "priprema": "Ređajte kolutove krompira i dinstano meso. Prelijte mešavinom jaja i mleka. Pecite na 200°C oko 45 min."},
    {"ime": "Palačinke", "slika": "palacinke.png", "vreme": "20 min", "tezina": "Lako", "sastojci": ["200g brašna", "2 jaja", "200ml mleka", "džem"], "priprema": "Umutite glatku smesu. Pecite tanke palačinke. Premažite džemom i urolajte."},
    {"ime": "Punjene paprike", "slika": "paprike.png", "vreme": "90 min", "tezina": "Srednje", "sastojci": ["6 babura", "500g mesa", "100g pirinča", "paradajz sok"], "priprema": "Punite paprike dinstanim mesom i pirinčem. Kuvajte u paradajz soku 90 minuta."},
    {"ime": "Piletina sa povrćem", "slika": "piletina.png", "vreme": "30 min", "tezina": "Lako", "sastojci": ["500g piletine", "tikvice", "paprika", "soja sos"], "priprema": "Pržite piletinu i povrće. Dodajte soja sos i kratko prodinstajte."},
    {"ime": "Proja", "slika": "proja.png", "vreme": "35 min", "tezina": "Lako", "sastojci": ["300g brašna", "3 jaja", "200g sira", "jogurt"], "priprema": "Izmešajte sve sastojke. Izlijte u pleh. Pecite na 200°C dok ne porumeni."},
    {"ime": "Rižoto", "slika": "rizoto.png", "vreme": "40 min", "tezina": "Srednje", "sastojci": ["300g pirinča", "400g pečuraka", "bujon"], "priprema": "Dinstajte pečurke i pirinač. Postepeno dolivajte bujon uz mešanje dok pirinač ne omekša."},
    {"ime": "Sarma", "slika": "sarma.png", "vreme": "4 sata", "tezina": "Srednje", "sastojci": ["kupus", "600g mesa", "suva rebra", "pirinač"], "priprema": "Uvijajte meso i pirinač u listove kupusa. Dodajte rebra i krčkajte 4 sata na tihoj vatri."},
    {"ime": "Šopska salata", "slika": "sopska.png", "vreme": "10 min", "tezina": "Početnik", "sastojci": ["paradajz", "krastavac", "luk", "feta sir"], "priprema": "Iseckajte povrće. Pomešajte, posolite i narendajte dosta feta sira odozgo."}
]

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"recept": None}
    )

@app.get("/kuvaj")
async def kuvaj(request: Request):
    recept = random.choice(RECEPTI)
    return templates.TemplateResponse(
        request=request, name="index.html", context={"recept": recept}
    )

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)