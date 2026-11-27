from grandezza import Grandezza
from unita import Unità

grandezze =[Grandezza("Massa","kilogramma",[Unità("kilogrammo","kg",1),
                                            Unità("grammo","g",0.001), 
                                            Unità("pound","lb",0.453592),
                                            Unità("ounce","oz",0.0283495)]), 
            Grandezza("lunghezza","metro",[Unità("metro","m",1),
                                            Unità("pollice","in",0.0254),
                                            Unità("piede","ft",0.3048)]),
            Grandezza("tempo","secondo",[Unità("secondo","s",1),
                                            Unità("minuto","min",60),
                                            Unità("ora","h",3600),
                                            Unità("giorno","d",86400)])
            ]

def dammi_grandezze(g:list[Grandezza]):
    return [grand for grand in g]