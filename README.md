# Gridlux

Plugin pro desktopový Codex a ChatGPT Work obsahuje [pracovní postup Gridluxu](plugins/gridlux/skills/gridlux/SKILL.md). Agent z podkladů založí zakázku měření osvětlení, prověří možné duplicity, připojí vybrané půdorysy a uloží jejich první kalibraci. Výsledkem jsou odkazy na zakázku a editory výkresů. Agent potřebuje přístup k přihlášené instanci Gridluxu a jejím nástrojům WebMCP.

## Vyzkoušení verze 1.3.1

Na [instalační stránce Preview](https://preview.gridlux.app/about#ai-asistenti) zkopírujte pokyn do Codexu nebo ChatGPT Work. Oba režimy používají stejný plugin. Pokud klient nabízí nahrání vlastního pluginu, použijte [ZIP verze 1.3.1](https://github.com/BoeF01/gridlux-skills/releases/download/v1.3.1/gridlux-1.3.1.zip). Dostupnost instalace může spravovat správce pracovního prostoru.

V klientovi s podporou katalogů Git lze stejný plugin nainstalovat z tohoto repozitáře:

```sh
codex plugin marketplace add BoeF01/gridlux-skills --ref catalog-v1.3.1
codex plugin add gridlux-create-job@gridlux
```

Ověřte v detailu pluginu verzi 1.3.1 a otevřete nový chat. Pro test zadejte „Na preview.gridlux.app založ zakázku z přiložené projektové dokumentace.“ Pokud jste dříve ručně nainstalovali samostatný osobní skill 1.3.0, při testování jej vypněte, aby klient vybíral nový plugin. Týmová pravidla uložená mimo plugin zůstanou dostupná i po jeho aktualizaci. Plugin můžete odebrat ve správě pluginů.

## Příprava vydání

`python3 scripts/package.py` sestaví z aktuálního commitu jeden ZIP do `dist/<commit>/`. Soubor `release.json` uvádí verzi, zdrojový commit a SHA-256 archivu. Repozitářový katalog a ZIP používají stejnou složku `plugins/gridlux`.
