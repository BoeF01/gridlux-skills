# Gridlux

Gridlux propojuje podklady pro měření osvětlení se zakázkou, vybranými půdorysy a první kalibrací. Oba klientské balíčky vycházejí ze [stejného pracovního postupu](skills/gridlux/SKILL.md).

## Verze 1.3.0

Agent ověří možnou duplicitu mezi rozpracovanými zakázkami, uloží jednoznačně zadanou zakázku, připojí vybrané listy a uloží jejich první způsobilou kalibraci. Výsledkem jsou odkazy na zakázku a editory výkresů. Potřebuje přístup k přihlášenému Gridluxu a k nástrojům WebMCP pro kroky požadované uživatelem.

## Instalace ověřeného vydání

- **Codex** — Rozbalte soubor pro Codex a uložte celý adresář `gridlux` do osobního adresáře `~/.agents/skills/`. V novém chatu ověřte verzi v metadatech skillu. Pro aktualizaci nahraďte jen adresář tohoto skillu novou verzí. Pro návrat použijte archiv předchozího vydání. Odinstalujete jej odebráním adresáře `gridlux`.
- **ChatGPT Work** — Soubor pro ChatGPT Work nahrajte jako ZIP v nabídce pro instalaci vlastního pluginu. Může ji spravovat správce pracovního prostoru. Verzi ověřte v detailu pluginu a otevřete nový chat. Pro aktualizaci či návrat použijte správu stejného pluginu a odpovídající archiv. Pokud klient místo aktualizace vytvoří další položku Gridlux, zvolte požadovanou verzi a starší kopii odeberte. Plugin lze odebrat ve správě pluginů.

Vlastní týmová pravidla patří do samostatného dokumentu uživatele či organizace. Aktualizace balíčku je tak zachová. Příklad prvního zadání je „Založ v Gridluxu zakázku z přiložené dokumentace.“

## Příprava vydání

`python3 scripts/package.py` sestaví z aktuálního commitu dva archivy do `dist/<commit>/`. Záznam `release.json` obsahuje verzi, zdrojový commit a SHA-256 obou souborů. Sestavení na disku nepublikuje vydání. K vydání se přikládají stejné ověřené bajty.
