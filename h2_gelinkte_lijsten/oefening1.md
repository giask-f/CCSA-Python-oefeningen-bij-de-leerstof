KnoopDubbel
---
    - vorige: KnoopDubbel
    - volgende: KnoopDubbel
    - data: Element
    ---
    + KnoopDubbel()


Invoer /
Uitvoer: een nieuwe KnoopDubbel werd aangemaakt
1: FUNCTION KnoopDubbel
2:   vorige <- null
3:   data <- null
4:   volgende <- null
5: END FUNCTION

Invoer
Uitvoer: een lege dubbelgelinkte lijst
1: FUNTION DubbelGelinkteLijst
2:  eerste <- nieuwe KnoopDubbel()
3:  laatste <- nieuwe KnoopDubbel()
4:  eerste.volgende <- laatste
5:  laatste.vorige <- eerste
6: END FUNCTION

Invoer: ref verwijst naar een geldige DubbelKnoop binnen de DubbelGelinkteLijst
Uitvoer: de DubbelGelinkteLijst zonder het verwijderde element
1: FUNCTION verwijder(ref)
6:  return x
7: END FUNCTION 


Invoer: data x en dubbellijst 
Uitvoer: knoopdubbel met data x
functie ZoekVanTweeKanten(x)
    ref1 = eerste.volgende
    ref2 = laatste.vorige
    while  ref1 != ref2:
        if ref1.data == ref1:
            return ref1
        if ref2.data == ref2:
            return ref2
        ref1 = ref1.volgende
        ref2 = ref2.vorige
    return null  



