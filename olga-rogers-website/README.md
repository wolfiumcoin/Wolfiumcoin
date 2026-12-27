# olgarogersrealtor.com — web pro Olgu Rogers

Statický web v angličtině. Náhled: otevřete `site/index.html` v prohlížeči.
Úpravy: údaje jsou v `CONFIG` v `build.py`, potom `python3 build.py`.

## Před spuštěním
- [ ] Brokerage (na Floridě povinné v reklamě), číslo licence, telefon, e-mail, adresa
- [ ] Fotka a text "About"; fotky komunit a nemovitostí
- [ ] Ověřit komunity (Miami Beach, Brickell, Coral Gables, Coconut Grove, Aventura jsou můj návrh)
- [ ] Nechat texty a disclaimery schválit brokerem
- [ ] IDX přístup, potom `demo_listings: False` a napojit feed
- [ ] `form_endpoint` pro formuláře (teď jen otevřou e-mail návštěvníka)
- [ ] Koupit olgarogersrealtor.com (Namecheap), nahrát složku `site/` na hosting a nastavit DNS
- [ ] Ověřit, že Olga je členkou NAR (jinak nesmí mít "realtor" v doméně)

## MLS / IDX
Nejrychlejší cesta: ve Flexmls/Matrix vygenerovat bezplatný IDX odkaz pro vložení do stránky,
vložit ho do `idx_url` v `build.py` a spustit build. Ukázkové listingy tím zmizí.
Žádost o datový feed: https://rworld.com/idx

Přihlášení do MLS nestačí a heslo se do webu nedává. Broker musí schválit IDX přístup u MLS.
Pak buď hotový IDX widget (rychlejší, měsíční poplatek), nebo datový feed (vyžaduje server,
který drží klíč). Ukázková data čte jen `site/assets/app.js` a `build.py`. Povinný MLS disclaimer
a uvedení listing brokera se doplní podle pravidel MLS.

## Oproti vzoru chybí
Store, Social Media feed, Playbook, slideshow, chat okno a obsah News.

## Kde jsme skončili (27. 12. 2026)
- Web je hotový jako první verze, větev `claude/busy-thompson-he4qj5`. Zatím nezveřejněný.
- Brokerage: LoKation Real Estate. MLS: BeachesMLS (ne Miami).
- Vzor: https://stephmaillard.com/ (struktura a styl; texty a fotky se nekopírují).
- Doména olgarogersrealtor.com: volná, koupit na Namecheap (zatím nepotvrzeno, že je koupená).

### Další kroky
1. Ve Flexmls/Matrix vytvořit bezplatný IDX odkaz a vložit do `idx_url`.
2. Doplnit licenci, telefon, e-mail, adresu, fotku a text About.
3. Ověřit členství v NAR (kvůli "realtor" v doméně) a zeptat se LoKation na schválení webu.
4. Zveřejnit: hosting (např. Netlify) a DNS na Namecheap.
