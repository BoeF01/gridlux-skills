# Najdi nebo založ zakázku

Pokud uživatel odkazuje na otevřenou zakázku, ověř její číslo a budovu. Jindy najdi cílovou zakázku v seznamu a otevři ji přes `open_job` s veřejným číslem nebo přes odkaz u výsledku. Při více možnostech předej odkazy a nech uživatele vybrat. Úkol s existující zakázkou pokračuje na jejím detailu.

## Před založením

Zjisti místo měření z technické zprávy, situace nebo razítka výkresu. Do ulice zahrň doložené číslo domu. Parcelu zapiš včetně „st.“ či lomítka. Odliš adresu stavby od adresy investora a projektanta. Pokud si zdroje odporují, uveď obě hodnoty a odkud pocházejí. Ptej se na údaje potřebné ke správné zakázce. Nedoložené volitelné pole vynech.

I při pokynu „založ novou“ prověř možné duplicity pomocí `filter_jobs` se stavy `["preparation","ready","measured"]`. Hledej podle dostupného čísla zakázky, objednávky či nabídky a charakteristické části názvu budovy. Filtr prohledává právě tato pole. Máš-li jen adresu, na malém seznamu ověř kandidáty podle detailu. U širokého nebo neúplného výsledku si vyžádej vhodný rozlišovací údaj.

Je-li některá rozpracovaná zakázka možnou shodou, ukaž její číslo, budovu a klikací odkaz z výsledku. Nech uživatele rozhodnout, zda ji použít, nebo založit další měření. Samotné ověření duplicity končí odpovědí v chatu.

## Založení a ověření

Po úspěšné kontrole bez shody nebo po volbě nové zakázky použij `open_new_job` a ve formuláři `prefill_new_job`. Výslovně určený rozepsaný formulář můžeš použít přímo. Při konfliktu zachovej ručně zadané hodnoty a vyřeš rozdíl s uživatelem. Ověř zejména budovu, adresu, parcelu a zadaný účel měření.

Při jasném pokynu k založení a platném formuláři zavolej `save_new_job`. Pokud uživatel chce nejdřív kontrolu, ukaž mu formulář a vyčkej. Stejná akce umí uložit i ručně vyplněný formulář. Po `saved` otevři vrácený odkaz a ověř číslo a budovu. Při `already_created` porovnej odkazovanou zakázku s požadavkem; pozdější změny formuláře nemusely být uloženy. Další dokumenty přidávej v kontextu ověřené zakázky.
