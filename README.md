# Capitals de comarca

🎮 **Juga ara:** https://leodavinci16.github.io/capitals_comarca/

Un joc per aprendre les capitals de les comarques de Catalunya. Funciona directament al navegador, sense instal·lar res, i és igual de còmode a l'ordinador que al mòbil.

## Com funciona

El test recorre **totes les 43 comarques** (les 42 comarques i la Val d'Aran) en ordre aleatori, sense repetir-ne cap. Escriu la resposta i prem **Comprova** o la tecla **Enter**.

### Modes de joc

Amb el selector de dalt a la dreta pots triar:

- **Comarca → capital:** et donem la comarca i has d'escriure'n la capital. És el mode per defecte.
- **Capital → comarca:** et donem la capital i has d'escriure de quina comarca és.
- **Aleatori:** a cada pregunta es decideix a l'atzar si et donem una comarca o una capital. Per veure-ho clar, la pregunta surt en un color i la caixa de resposta en l'altre: **blau per a les comarques** i **taronja per a les capitals**.

Si canvies de mode enmig d'un test, es reinicia (abans et demanarà confirmació).

### Respostes flexibles

No cal escriure-ho tot perfecte. S'ignoren les majúscules, els accents, els apòstrofs i els espais, i l'article del davant és opcional. Per exemple, per a *Vilafranca del Penedès* es consideren correctes:

- `Vilafranca del Penedès`
- `vilafranca del penedes`
- `Vilafranca`

Passa el mateix amb els noms de les comarques.

### Acabar abans i revisar errors

A partir de la pregunta 5 apareix el botó **Acaba el test ara**. La nota es calcula sobre les comarques que has respost, no sobre el total. Al final, tant si has acabat el test com si l'has aturat, veuràs una taula amb els teus errors: què havies respost i quina era la resposta correcta.

## Fitxers

| Fitxer | Descripció |
| --- | --- |
| `index.html` | Pàgina i lògica del joc (JavaScript) |
| `style.css` | Estils |
| `220105_capitals_comarca.py` | Versió original per a consola, feta fa anys |

## Executar-lo en local

Descarrega el repositori i obre `index.html` amb el navegador.

## Com s'ha fet

El joc el va crear **LeoDaVinci16** fa uns anys, primer com a petit programa de consola en Python i després com a pàgina web senzilla amb HTML, CSS i JavaScript.

Més endavant li va demanar a **Claude** (Anthropic) que hi fes diverses millores: respostes flexibles, la tecla Enter, el recorregut complet de les comarques, la pàgina d'errors i la nota parcial, els tres modes de joc i l'adaptació a pantalles estretes. Claude també va corregir algunes dades (Tortosa és la capital del Baix Ebre i Amposta la del Montsià, i hi va afegir la Val d'Aran). Els commits i la publicació els fa LeoDaVinci16.

## Autoria

- Idea i versió original: LeoDaVinci16
- Millores: Claude, amb LeoDaVinci16 dirigint els canvis
