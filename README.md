# Gridlux

Plugin pro desktopový Codex a ChatGPT Work obsahuje [pracovní postup Gridluxu](plugins/gridlux/skills/gridlux/SKILL.md). Agent z podkladů založí zakázku měření osvětlení, prověří možné duplicity, připojí vybrané půdorysy a uloží jejich první kalibraci. Výsledkem jsou odkazy na zakázku a editory výkresů. Agent potřebuje přístup k přihlášené instanci Gridluxu a jejím nástrojům WebMCP.

## Instalace a vyzkoušení

Na [instalační stránce Preview](https://preview.gridlux.app/about#ai-asistenti) zkopírujte pokyn do Codexu nebo ChatGPT Work. Oba režimy používají stejný plugin. U každého [vydání na GitHubu](https://github.com/BoeF01/gridlux-skills/releases) najdete příkazy pro instalaci dané verze z katalogu i ZIP pro ruční nahrání. Dostupnost instalace může spravovat správce pracovního prostoru.

Ověřte v detailu pluginu verzi proti zvolenému vydání a otevřete nový chat. Pro test zadejte „Na preview.gridlux.app založ zakázku z přiložené projektové dokumentace.“ Pokud jste dříve ručně nainstalovali samostatný osobní skill 1.3.0, při testování jej vypněte, aby klient vybíral nový plugin. Týmová pravidla uložená mimo plugin zůstanou dostupná i po jeho aktualizaci. Plugin můžete odebrat ve správě pluginů.

## Příprava vydání

`python3 scripts/package.py` sestaví z aktuálního commitu jeden ZIP do `dist/<commit>/`. Soubor `release.json` uvádí verzi, zdrojový commit a SHA-256 archivu. Repozitářový katalog a ZIP používají stejnou složku `plugins/gridlux`.
