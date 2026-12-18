# Ramey-memot: förhandsregistrering av ordtestet (fas 4)

Upprättad 2026-12-17 innan förväxlingsmatrisen är byggd och innan något resultat från den nya metoden finns. Box-filens skapandetid är tidsstämpeln.

## Metod som låses

1. Pixelbaserad avkodning av varje rad med jämn bokstavsfördelning (ingen språkmodell).
2. Förväxlingsmatris lärd ur memots övriga rader med engelsk ordlista som språkmodell. Testraden ingår aldrig i inlärningen av den matris som används på testraden.
3. Poäng för ett kandidatord = summan av log-sannolikheten per bokstav efter rättning med matrisen. Ingen språkmodell i poängen.
4. Rang = kandidatens plats bland alla ord av samma längd i ordlistan (60 000 engelska ord).
5. Två vyer redovisas: primärvy med startmallen (Teletype Model 28, versalhöjd 90, breddskala 1,31) och sekundärvy med de data-anpassade mallarna.
6. Ordlängderna tas från pixelsegmenteringen. Om en positions längd inte stämmer med kandidatens längd redovisas det som "längd stämmer inte".

## Kontrollord och giltighetskrav

- Rad L3: FORT, WORTH, TEX.
- Rad L2: AND (position 1), THE (positionerna 2, 5 och 10), OF (position 4).

Testet räknas som giltigt bara om minst 6 av dessa 8 kontrollord hamnar bland de bästa 5 % i primärvyn.

## Kandidater

Bekräftande (tidigare föreslagna läsningar, inte framtagna av modellen):

- Position 3 (7 bokstäver): VICTIMS, VIEWING, REMAINS
- Position 6 (5 bokstäver): WRECK
- Position 7 (3 bokstäver): YOU
- Position 8 (9 bokstäver): FORWARDED
- Position 9 (2 bokstäver): TO

Utforskande (föreslagna av modellen på samma data i fas 3, därför inte bekräftande):

- Position 3: FINDING
- Position 6: MAJOR
- Position 7: WAS

## Beslutsregler

- Får stöd: bland de bästa 1 % i båda vyerna.
- Förenlig: bland de bästa 5 % i båda vyerna.
- Motsägs: sämre än de bästa 20 % i båda vyerna.
- Annars: oavgjort.
- Parvis: A föredras framför B om poängskillnaden är minst 6,9 i båda vyerna.

## Förbehåll som gäller oavsett utfall

- Typsnittet är Model 28, inte Model 15.
- Sannolikheterna på verkliga data har varit överdrivet säkra. Rang väger därför tyngre än poängskillnad.
- Resultat för utforskande kandidater är inte bevis.
