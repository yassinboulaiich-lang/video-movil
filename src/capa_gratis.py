import json
P=lambda s,tam=48,c="#FFD84A",ct="#2B1450",r=-3: [s,tam,c,ct,r]
C=lambda n,k: ["c7",k,0,1.0,"cuenta",{"n":n,"x":540,"y":455,"k":.60}]
M=lambda p,s,dt,n,**k: [p,s,dt,.9,"mas",{"a":["+%d"%n,80,"#FFD84A"],**k}]
U=lambda p,s: [p,s,.05,.9,"mas",{"a":["+1",96,"#5BFFA0"],"x":330,"y":640}]
pts=[[p,"",-.02,99,"puntos",{}] for p in ("t1","t2","t3","t4","t5")]
J=dict(nombre="ANTOJO",bajo=[60,130,255],alto=[255,60,90],con_barra=["g1","g4","d2","d3","e1","e2","e4"],
claves="casa querías llavero bolígrafos banco tuyo gratis experimento chocolates buenísimo quince normalito mayoría lógico céntimo catorce espera vota ganó siete diez diferencia misma alegría cerebro cuentas test comprado envío sobres kétchup cola necesitabas cajón cierra truco euro respuesta quieres sígueme cabeza abras".split(),
niveles=[["g1","",0,.70],["g1","querías",0,.55],["g2","",0,.55],["g2","bolígrafos",0,.68],["g3","",0,.68],["g3","tuyo",0,.6],["g4","",0,.6],["g4","gratis",0,1.],["c4","",0,.35],["c4","lógico",0,.4],["c5","",0,.4],["c5","gratis",0,1.],["d2","",0,.6],["d2","alegría",0,1.],["d3","",0,1.],["d3","cuentas",0,1.],["e1","",0,.6],["e1","eso",0,.35],["e2","",0,.35],["e2","no,",0,.1],["e2","gratis",-.3,.1],["e2","gratis",0,.9],["e4","",0,.1],["e4","abras",0,.15],["e4","abras",.4,.55],["e4","pregúntate",.4,.69]],
ganchos=[M("g2","llavero",.05,10,x=250,y=560),M("g2","bolígrafos",.05,30,x=800,y=560),["g3","",.25,1.5,"peg",{"a":P("QUÉDATE: HAY TEST",46),"x":500,"y":1385}],M("g4","gratis",.05,60),["c1","",.25,1.9,"peg",{"a":P("ESTUDIO REAL",48,"#22C07A","#FFFFFF",-4),"x":500,"y":1385}],
["c5","gratis",.25,9,"aviso",{"a":["Cerebrito","¡GRATIS! ¡CORRE! 🏃".replace(" 🏃","")],"y":468}],["c6","bueno",0,9,"peg",{"a":P("¿A o B? COMENTA",50),"x":500,"y":1385}],C(3,"tres"),C(2,"dos"),C(1,"uno")]+pts+[U("t2","envío"),U("t3","kétchup"),U("t4","necesitabas"),["t5","cajón",.0,9,"peg",{"a":P("¿TU NOTA? 0, 1, 2 o 3",46),"x":500,"y":1385}]],
suma=[["t2","envío",0],["t3","kétchup",0],["t4","necesitabas",0]],sin_texto=["c7"])
json.dump(J,open("../videos/gratis/capa.json","w"),ensure_ascii=False,indent=1)
