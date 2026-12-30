import json
# tiempos provisionales en planos.json hasta tener la voz
C=lambda n,k: ["k5",k,0,1.0,"cuenta",{"n":n,"x":540,"y":455,"k":.60}]
P=lambda s,tam=48,c="#FFD84A",ct="#2B1450",r=-3: [s,tam,c,ct,r]
M=lambda p,s,dt,n: [p,s,dt,.9,"mas",{"a":["+%d"%n,80,"#FFD84A"]}]
U=lambda p,s: [p,s,.05,.9,"mas",{"a":["+1",96,"#5BFFA0"],"x":330,"y":640}]
pts=[[p,"",-.02,99,"puntos",{}] for p in ("t1","t2","t3","t4","t5")]
J=dict(nombre="ALERTA",bajo=[60,130,255],alto=[255,120,30],con_barra=["v1","v2","v3","b1","b2","b3","e3","e5"],
claves="vibrar móvil vibrado nada ahora mesa loco trescientos estudiantes cuántos diez mitad todos nueve cerebro mensaje vigila bolsillo pantalón escriben cien perderse test sonara hora buscado hablabas tiene quita avisos cámbialo guardia menos sígueme vibra pierna".split(),
niveles=[["v1","",0,.60],["v1","vibrar",0,.8],["v1","vibrado",0,1.],["v1","vibrado",.35,.35],["v2","",0,.35],["v2","sacas",0,.6],["v2","nada",0,.2],["v3","",0,.25],["v3","ahora",0,1.],["v3","nada",.1,.1],["b1","",0,.35],["b1","mensaje",0,.55],["b2","",0,.55],["b2","bolsillo",0,.7],["b3","",0,.5],["b3","roza",.1,.8],["b3","escriben",0,1.],["e3","",0,.2],["e3","guardia",0,.05],["e3","menos",-.05,.05],["e3","menos",.15,.5],["e5","",0,.05],["e5","vibra",0,.08],["e5","vibra",.35,.45],["e5","pregúntate",.5,.59]],
ganchos=[M("v1","vibrar",0,20),M("v1","vibrado",0,30),["v2","",.25,1.4,"peg",{"a":P("QUÉDATE: HAY TEST",46),"x":520,"y":1385}],M("v3","ahora",.05,60),["v4","estaba",0,9,"peg",{"a":P("NO ERA EL MÓVIL",50,"#FF2F5E","#FFFFFF",-4),"x":500,"y":1385}],["k2","",.25,1.9,"peg",{"a":P("ESTUDIO REAL",48,"#22C07A","#FFFFFF",-4),"x":500,"y":1400}],
["k3","",.15,9,"peg",{"a":P("¡VOTA!",64),"x":500,"y":1385}],["k4","c:",.4,9,"peg",{"a":P("¿A, B o C? COMENTA",46),"x":500,"y":1385}],C(3,"tres"),C(2,"dos"),C(1,"uno"),["b3","escriben",0,9,"aviso",{"a":["Nadie","No te ha escrito nadie"],"y":468}]]+pts+[U("t2","sonara"),U("t3","qué"),U("t4","hablabas"),["t5","tiene",.3,9,"peg",{"a":P("¿TU NOTA? 0, 1, 2 o 3",46),"x":500,"y":1385}]],
suma=[["t2","sonara",0],["t3","qué",0],["t4","hablabas",0]],sin_texto=["k5"])
json.dump(J,open("capa.json","w"),ensure_ascii=False,indent=1)
