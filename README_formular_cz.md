# Šablona formuláře (Word)

V repozitáři je připravená vyplnitelná šablona:

- `zadost_prispevek_sablona.docx`

## Jak je vyřešené „tečkování“

Formulář používá **tabulátory s tečkovaným vodicím znakem (leader dots)**.
To znamená, že:

- text, který doplňujete, se píše normálně,
- tečky jsou až za textem,
- při psaní se nepřepisují písmena.

## Jak formulář upravit ve Wordu

Pokud chcete, aby tečky byly ještě blíž textu:

1. Označte konkrétní řádek.
2. Otevřete **Domů → Odstavec → Tabulátory**.
3. U pozice tabulátoru nechte **Vodicí znak: 2 (tečky)**.
4. V dialogu **Písmo** případně zapněte jemné podtržení (volitelné).

## PDF verze

Nejstabilnější je nejdříve upravit `.docx` ve Wordu a následně uložit jako PDF:

- **Soubor → Uložit jako → PDF**.

Pokud chcete opravdu vyplnitelný PDF formulář (s klikacími poli), je potřeba doplnit formulářová pole (např. v Adobe Acrobat).

## Generování šablony znovu

Soubor je generovaný skriptem:

- `generate_form.py`

Spuštění:

```bash
python3 generate_form.py
```
