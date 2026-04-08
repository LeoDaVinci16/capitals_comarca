import random
capitals_dict = {
    'Alabama': 'Montgomery',
    'Alaska': 'Juneau',
    "Alt Camp": "Valls",
    "Alt Empordà": "Figueres",
    "Alt Penedès": "Vilafranca del Penedès",
    "Alt urgell": "Seu d'Urgell",
    "Alta Ribagorça": "Pont de Suert",
    "Anoia": "Igualada",
    "Bages": "Manresa",
    "Baix Camp": "Reus",
    "Baix Empordà": "Bisbal d'Empordà",
    "Baix Llobregat": "Sant Feliu de Llobregat",
    "Baix Penedès": "Vendrell",
    "Barcelones": "Barcelona",
    "Berguedà": "Berga",
    "Cerdanya": "Puigcerdà",
    "Conca de Barberà": "Montblanc",
    "Garraf": "Vilanova i la Geltrú",
    "Garrigues": "Borges Blanques",
    "Garrotxa": "Olot",
    "Gironès": "Girona",
    "Lluçanès": "Prats del Lluçanès",
    "Maresme": "Mataró",
    "Moianès": "Moià",
    "Montsià": "Tostosa",
    "Noguera": "Balaguer",
    "Osona": "Vic",
    "Pallars Jussà": "Tremp",
    "Pallars Sobirà": "Sort",
    "Pla d'Urgell": "Mollerussa",
    "Pla de l'Estany": "Banyoles",
    "Priorat": "Falset",
    "Ribera d'Ebre": "Mora d'Ebre",
    "Ripollès": "Ripoll",
    "Segarra": "Cervera",
    "Segrià": "Lleida",
    "Selva": "Santa Coloma de Farners",
    "Solsonès": "Solsona",
    "Tarragonès": "Tarragona",
    "Terra Alta": "Gandesa",
    "Urgell": "Tàrrega",
    "Vallès Occidental": "Sabadell",
    "Vallès Oriental": "Granollers",
}


num_queries = 15

for state in random.sample(capitals_dict.keys(), num_queries):
    capital = capitals_dict[state]

    capital_guess = input('Quina es la capital de: ' + state + '?')

    if capital_guess == capital:
        print('Correcte! Bona feina')
    else:
        print('Incorrecte, la capital de ' + state + ' es ' + capital + '.')

print('Tot fet.')
