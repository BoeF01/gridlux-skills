# Vyber a nahraj půdorysy

Projdi výkresy a podle obsahu a razítka vyber skutečné půdorysy. U každého uveď označení výkresu, podlaží, revizi či variantu, název souboru a fyzickou stranu PDF počítanou od 1. Řezy, pohledy a situace mohou vypadat podobně.

V cílové zakázce přečti `list_floor_plans` až po `nextOffset: null`. Položky rozlišuj podle ID. Název souboru, číslo stránky a velikost mohou ukazovat na shodu. Totožnost ověř podle stejného zdroje, výkresu, stránky a revize nebo dříve přijatého ID pro tentýž list. Ověřený protějšek použij znovu. Při nejistotě ukaž uživateli kandidáty s odkazy.

Nech uživatele vybrat konkrétní listy. Pokud je jednoznačně vybral už v zadání, pokračuj s tímto výběrem. V plném postupu předáš ke kalibraci i znovu použitý vybraný list.

Z detailu zavolej `open_new_document`. Do souborového pole přilož schválený originál. Vyžaduje-li výběr souboru uživatele, ukaž mu tento formulář. Na formuláři zavolej pro každý určený list `upload_floor_plan` se skutečným jménem souboru, výstižným názvem výkresu a fyzickým číslem stránky PDF. U obrázku stránku vynech. Při zpracování náhledu vyčkej. Při konfliktu souboru či názvu zachovej rozepsanou práci. Výběr stránky z originálu obstará Gridlux.

Po `uploaded` nebo `already_uploaded` si uchovej ID listu. Po nejistém výsledku ověř stejný list v úplném seznamu ještě před opakováním. Nakonec ověř vybrané listy na detailu zakázky podle ID a názvu a předej odkaz na zakázku. Při požadavku na samotné nahrání tím úkol končí.
