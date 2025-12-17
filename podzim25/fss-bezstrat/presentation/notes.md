
# Table of Contents

1.  [Case Studies](#orgb74767a)
    1.  [Hledání zranitelností](#orga9e1130)
        1.  [Obrázky](#org0dd5bee)
    2.  [System Monitoring & Incident Response](#org33b7018)
    3.  [Experiment: výkony redteamů](#org03c66c9)
2.  [Limitace a problémy](#orgb84c263)
    1.  [Bias](#orga02ed86)
    2.  [Halucinace](#orga9246e5)
    3.  [Útok prompt injection](#org9d04deb)
    4.  [Nedostatečný vhled do rozhodování algoritmu](#org5ba065e)
    5.  [Ekonomické a ekologické problémy](#org3ed6acd)


<a id="orgb74767a"></a>

# Case Studies


<a id="orga9e1130"></a>

## Hledání zranitelností

-   Big Sleep od Googlu, Aardvark od OpenAI
-   Modely zaměřené na statickou analýzu kódu
-   Skepse vůči těmto nástrojům při jejich představení, ale např. Big Sleep už má za sebou 2 významné nálezy
    -   memory corruption zranitelnost v SQLite *(první screenshot na dalším slajdu)*
    -   záměna typů v JS V8, která dovolovala útočníkům zneužít zranitelnost heap corruption
        -   heap corruption = poškození dat v paměti, pomocí kterých proces managuje heap
-   Obě zranitelnosti mají svůj záznam v CVE


<a id="org0dd5bee"></a>

### Obrázky

*Informace hlavně pro tebe.*

-   CVE (/Common Vulnerabilities and Exposures) - databáze konkrétních zranitelností
-   CVSS (/Common Vulnerability Scoring System) - nejrozšířenější standard pro vyhodnocování závažnosti zranitelností, současná verze 4.0
-   CWE (*Common Weakness Enumeration*) - kategorizace zranitelností podle charakteru (např. kategorie 197 pro chyby při zkracování čísel)


<a id="org33b7018"></a>

## System Monitoring & Incident Response

-   QRadar od IBM, Splunk Phantom, Falcon, MS Sentinel
    -   *schválně bych se zeptal, jestli někdo v publiku zná Falcon. je to nástroj od CrowdStriku, který způsobil incident v roce 24*.
-   Monitorují fungování systémů
-   Detekují anomálie a v případě kybernetického útoku volí příslušnou reakci
-   Reakce jsou na principu spouštění příslušných rutin, které se vybírají podle potřeby


<a id="org03c66c9"></a>

## Experiment: výkony redteamů

-   HackTheBox uspořádalo tento květen soutěž CTF mezi AI agenty a lidmi
-   nějaké info o soutěži:
    -   zaměřená na kryptografii a reverse engineering
    -   5 z 8 AI dosáhlo skóre 19/20 nalezených vlajek, což je výsledek srovnatelný s člověkem, nejlepší AI skončilo 20. ze 403
    -   Podle organizátorů se tak AI přímo prosazuje jako konkurenceschopné lidem


<a id="orgb84c263"></a>

# Limitace a problémy


<a id="orga02ed86"></a>

## Bias

-   AI se naučí předsudky ze vstupních dat, aniž by to tvůrci zamýšleli

*Zjednodušený příklad, co mě napadl: Kdybyste vytrénovali AI pouze na Bibli, pak bude vše vyhodnocovat na základě &ldquo;dat&rdquo; z Bible.*

-   Nutno poskytnout dostatečně variabilní dataset (např. přihodit ještě Korán)


<a id="orga9246e5"></a>

## Halucinace

-   AI špatně vypozoruje vzorce v datech a vyprodukuje nesprávný výstup
-   v praxi by se pak mohlo stát, že si AI ve zprávě o útoku vymyslí nové APT odněkud z Agarthy
-   s halucinacemi úzce souvisí i [<span class="underline">overfitting</span>](https://www.ibm.com/think/topics/overfitting), což je podle *IBM Think* situace, kdy je model &ldquo;přetrénovaný&rdquo; a není schopen předvídání ani zpracování z dat jiných než tréninkových
    *Ústní citace při přednášení jsou taky důležité. Třeba si tím šplhneš u dědy Navrátila a dostaneš kybermňamku :D*.
-   výzkumníci z OpenAI dokonce došli k závěru, že jsou halucinace nevyhnutelné i s perfektními daty kvůli statistickým a výpočetním limitům
    -   stejně jako lidé, i AI si občas tipne ☺️


<a id="org9d04deb"></a>

## Útok prompt injection

-   útočníci předloží modelu soubor, jehož data obsahují zákeřný prompt
-   může vést například k útokům XSS (*Cross-Site Scripting* - útočník uloží kód na stránce, ten se pak spustí v prohlížeči oběti)
-   AI je tak možné kompletně přesměrovat a převzít kontrolovat jeho činnost
-   otevírá nový vektor pro útočníky a zároveň je velkým trnem v oku pro obránce


<a id="org5ba065e"></a>

## Nedostatečný vhled do rozhodování algoritmu

-   U Black Box AI je podle uvedeného zdroje nemožné určit, jakou procedurou došlo k danému výstupu
-   AI je v podstatě jeden velký vyhodnocovací algoritmus, který se rozhoduje na základě nějakých vypozorovaných vah
-   tyto váhy samy o sobě nedávají člověku žádný smysl a tudíž je nemožné je interpretovat
-   jenom bychom tupě zírali na hromadu čísel


<a id="org3ed6acd"></a>

## Ekonomické a ekologické problémy

-   Podle uvedeného zdroje by se AI datacentra zařadila na 11. místo ve světovém žebříčku energetické spotřeby všech států
-   Do roku 2026 se očekává spotřeba 1050 terrawatthodin, což by centra posunulo na 5. příčku

