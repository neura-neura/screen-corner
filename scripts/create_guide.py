from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor,Color,white
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
import numpy as np, textwrap,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'output/pdf/guia_medicion_esquina_G51C.pdf'
OUT.parent.mkdir(parents=True,exist_ok=True)
import os
FONT=os.environ.get('GUIDE_FONT','/System/Library/Fonts/Supplemental/Arial.ttf');BOLD=os.environ.get('GUIDE_FONT_BOLD','/System/Library/Fonts/Supplemental/Arial Bold.ttf')
pdfmetrics.registerFont(TTFont('Arial',FONT));pdfmetrics.registerFont(TTFont('ArialB',BOLD))
W,H=612,792;M=40;INK=HexColor('#193646');BLUE=HexColor('#1677a5');ORANGE=HexColor('#bd591e');PALE=HexColor('#eef5f7');GRAY=HexColor('#586974'); MM=72/25.4
c=canvas.Canvas(str(OUT),pagesize=(W,H));c.setTitle('Guía de medición | Samsung G51C + tu soporte');c.setAuthor('Guía preparada a partir del 3MF proporcionado')
def txt(x,y,s,size=10,color=INK,bold=False):
 c.setFillColor(color);c.setFont('ArialB' if bold else 'Arial',size);c.drawString(x,y,s)
def lines(x,y,s,width=530,size=10,lead=15,color=INK):
 words=s.split();line=''
 for word in words:
  trial=(line+' '+word).strip()
  if pdfmetrics.stringWidth(trial,'Arial',size)>width:
   txt(x,y,line,size,color);y-=lead;line=word
  else:line=trial
 if line:txt(x,y,line,size,color);y-=lead
 return y
def base(num,title,sub):
 c.setFillColor(INK);c.rect(0,H-110,W,110,fill=1,stroke=0)
 txt(M,H-32,'GUÍA PRÁCTICA  /  SAMSUNG G51C PLANO',9,white,True)
 txt(M,H-61,title,23,white,True);txt(M,H-84,sub,10,white)
 c.setStrokeColor(HexColor('#d9e3e7'));c.line(M,34,W-M,34)
 txt(M,21,'Esquina inferior derecha, mirando la pantalla de frente.',8,GRAY)
 txt(W-78,21,f'{num} / 5',8,GRAY)
def arrow(x1,y1,x2,y2,color=BLUE):
 import math
 c.setStrokeColor(color);c.setFillColor(color);c.setLineWidth(1.3);c.line(x1,y1,x2,y2)
 a=math.atan2(y2-y1,x2-x1);p=c.beginPath();p.moveTo(x2,y2)
 for b in [a+2.65,a-2.65]:p.lineTo(x2+7*math.cos(b),y2+7*math.sin(b))
 p.close();c.drawPath(p,fill=1,stroke=0)
def dim(x1,y1,x2,y2,label,dy=8):
 arrow(x1,y1,x2,y2);arrow(x2,y2,x1,y1)
 tw=pdfmetrics.stringWidth(label,'ArialB',10);c.setFillColor(white);c.rect((x1+x2-tw)/2-4,(y1+y2)/2+dy-3,tw+8,14,fill=1,stroke=0)
 txt((x1+x2-tw)/2,(y1+y2)/2+dy,label,10,BLUE,True)
def box(x,y,w,h,title,body):
 c.setFillColor(PALE);c.roundRect(x,y,w,h,8,fill=1,stroke=0);txt(x+12,y+h-23,title,11,INK,True);lines(x+12,y+h-42,body,w-24,10,14)
def field(x,y,label,w=170):
 txt(x,y,label,10,INK,True);c.setStrokeColor(GRAY);c.line(x,y-21,x+w,y-21);txt(x+w-18,y-17,'mm',8,GRAY)
def dot(x,y,label,color=ORANGE):
 c.setFillColor(color);c.circle(x,y,4,fill=1,stroke=0);txt(x+8,y+4,label,10,color,True)
def end():c.showPage()
# 1
base(1,'Tu pieza ya está medida','No necesitas volver a medir el soporte ni sus tornillos.')
lines(M,657,'Analicé las mallas del 3MF en milímetros, con la escala original (100%). El archivo contiene un soporte y dos tornillos. Estas son medidas del modelo digital; la impresión puede variar un poco.',530,10,15)
# actual mesh section oriented for bottom mount, front to left
edges=np.load(ROOT/'tmp/pdfs/section_clamp.npy')
def profile(ox,oy,s):
 c.setStrokeColor(INK);c.setLineWidth(.8)
 for e in edges:
  p=c.beginPath();p.moveTo(ox+e[0,0]*s,oy-e[0,1]*s);p.lineTo(ox+e[1,0]*s,oy-e[1,1]*s);c.drawPath(p)
profile(193,450,2.15)
# nominal empty throat
xx=lambda y:193+y*2.15; yy=lambda z:450-z*2.15
c.setStrokeColor(BLUE);c.setDash(3,3);c.line(xx(-9.8486),yy(-21.7502),xx(-9.8486),yy(-45));c.line(xx(40.9514),yy(-21.7502),xx(40.9514),yy(-45));c.setDash()
dim(xx(-9.8486),yy(-43),xx(40.9514),yy(-43),'50.8 mm')
txt(80,565,'FRENTE',9,GRAY,True);txt(295,565,'ATRÁS',9,GRAY,True)
arrow(430,500,xx(47),yy(-34.45),ORANGE);lines(432,512,'Aquí van los tornillos',125,10,13,ORANGE)
arrow(70,430,xx(-12),yy(-30),BLUE);lines(43,423,'Labio que abraza el marco frontal',115,10,13)
txt(73,322,'Sección calculada de tu malla; orientación para montaje inferior.',8,GRAY)
# back support schematic
x0,y0=62,193;s=3.1
c.setStrokeColor(INK);c.setFillColor(PALE);c.roundRect(x0,y0,76.2*s,25.4*s,4,fill=1,stroke=1)
for x in [19.05,57.15]:
 c.setFillColor(white);c.circle(x0+x*s,y0+12.7*s,5*s,fill=1,stroke=1)
 dot(x0+x*s,y0+12.7*s,'')
dim(x0+19.05*s,y0-20,x0+57.15*s,y0-20,'38.1 mm')
txt(62,292,'DOS APOYOS TRASEROS',10,INK,True)
lines(325,266,'Ancho total: 76.2 mm. Abertura interior sin tornillos: 50.8 mm. Punta de cada tornillo: Ø ~10 mm. Largo total de cada tornillo: 69.85 mm.',245,10,16)
box(40,58,532,83,'Lo que falta es la forma del monitor','La mordaza debe abrazar el plástico del marco. El adaptador irá entre la carcasa trasera y las puntas de los tornillos. No apoyes ni aprietes contra la imagen de la pantalla.')
end()
#2
base(2,'1. Marca dónde irá','Necesitas: regla, papel, lápiz, cinta y un poco de cartón.')
lines(M,658,'Presenta el soporte vacío, sin teléfono y sin apretarlo. Muévelo al lugar donde sí puedas usarlo. Si la curvatura impide asentarlo, sostenlo en esa posición para marcar los dos puntos.',530,11,16)
# front monitor
c.setStrokeColor(INK);c.setFillColor(PALE);c.roundRect(65,390,310,190,8,fill=1,stroke=1);c.setFillColor(white);c.rect(75,412,290,158,fill=1,stroke=1)
txt(83,547,'PANTALLA VISTA DE FRENTE',9,GRAY,True)
c.setFillColor(ORANGE);c.rect(297,390,78,22,fill=1,stroke=0);dot(320,400,'');dot(352,400,'')
arrow(464,437,370,402,ORANGE);lines(413,476,'Tu derecha al estar frente al monitor',145,11,15,ORANGE)
lines(65,365,'La esquina es esta. Desde atrás se verá al lado izquierdo.',400,10,15)
# rear zoom label no mirror confusion
x=95;y=217
c.setStrokeColor(INK);c.setLineWidth(2);c.line(x,y,x+370,y);c.line(x,y,x,y+110);c.setLineWidth(1)
txt(107,319,'VISTA POR DETRÁS: ESTA ES LA MISMA ESQUINA',9,INK,True)
for px,label in [(x+66,'S1'),(x+184,'S2')]:
 dot(px,y+40,label);c.setStrokeColor(GRAY);c.setDash(2,3);c.line(px,y+7,px,y+98);c.setDash()
dim(x,y+80,x+66,y+80,'D',5);dim(x+223,y,x+223,y+40,'H',4)
txt(337,269,'S1 = tornillo más cercano',9);txt(337,254,'al borde lateral.',9);txt(337,235,'S2 = el otro tornillo.',9)
field(48,167,'D: borde lateral a S1',235);field(322,167,'H: borde inferior a los centros',235)
lines(48,112,'Pon cinta sobre la carcasa y marca S1 y S2 tocando muy suavemente con las puntas. Mide D y H sobre esa cinta. La separación S1-S2 ya la tengo: 38.1 mm.',510,10,15)
lines(48,65,'Si el soporte asienta por completo bajo el monitor, H debería ser ~12.7 mm. Confírmalo con la posición real; no lo fuerces para obtener ese valor.',510,9,13)
end()
#3
base(3,'2. Copia la curva','Con cartón, sin calcular radios ni usar calibrador.')
lines(M,657,'Necesito dos perfiles verticales: uno que pase por S1 y otro por S2. Cada perfil debe mostrar desde el borde inferior hasta unos 30 mm hacia arriba. Son dos zonas distintas de la misma esquina.',530,11,16)
# three steps cards
for bx,title,body in [(40,'A. Recorta','Corta una tarjeta de cartón de unos 8 × 8 cm. Dibuja una línea a 30 mm del borde inferior.'),(222,'B. Ajusta','Presenta un canto contra la parte trasera. Recorta poco a poco ese canto hasta que siga la curva.'),(404,'C. Dibuja','Pon la tarjeta sobre papel y traza su canto. Marca dónde estaba el borde inferior del monitor.')]:
 box(bx,486,168,116,title,body)
# diagram vertical rear shell assumed rightside
c.setFillColor(PALE);c.setStrokeColor(INK)
p=c.beginPath();p.moveTo(150,268);p.lineTo(150,443);p.lineTo(195,443);p.curveTo(215,395,230,331,205,285);p.lineTo(195,268);p.close();c.drawPath(p,fill=1,stroke=1)
txt(77,452,'MONITOR',10,INK,True)
# card complement fitted small gap represented
c.setFillColor(HexColor('#f3e7d4'));p=c.beginPath();p.moveTo(204,268);p.curveTo(241,326,225,392,204,443);p.lineTo(356,443);p.lineTo(356,268);p.close();c.drawPath(p,fill=1,stroke=1)
txt(256,351,'CARTÓN',12,INK,True)
arrow(423,385,224,389,ORANGE);lines(405,421,'Este canto copia la curva trasera.',145,10,14,ORANGE)
c.setDash(3,3);c.setStrokeColor(BLUE);c.line(123,268,378,268);c.setDash();txt(252,249,'Marca: borde inferior',9,BLUE,True)
dim(387,268,387,443,'30 mm',8)
lines(40,216,'Haz una tarjeta para S1 y otra para S2. Usa cartón delgado (por ejemplo, de una caja de cereal). Basta con que el canto siga la carcasa sin doblar ni presionar el cartón.',530,10,15)
box(40,106,532,71,'Cómo mandarme cada perfil','Fotografía el contorno trazado sobre una hoja plana, con una regla al lado y la cámara justo encima. Escribe S1 o S2 y señala ARRIBA y BORDE INFERIOR. Conserva las tarjetas.')
lines(40,77,'Estos perfiles son una aproximación manual para un primer prototipo. Si queda un hueco visible entre cartón y carcasa, márcalo en vez de ocultarlo.',530,9,13)
end()
#4
base(4,'3. Completa la forma','Una vista desde abajo y el espesor en los dos apoyos.')
lines(M,657,'La esquina también cambia de forma de izquierda a derecha. Por eso necesito una tercera tarjeta: su canto debe copiar la curva horizontal a la altura de S1 y S2 (H).',530,11,16)
# top view back contour
c.setStrokeColor(INK);c.setFillColor(PALE)
p=c.beginPath();p.moveTo(80,487);p.lineTo(477,487);p.lineTo(477,547);p.curveTo(362,565,205,541,80,514);p.close();c.drawPath(p,fill=1,stroke=1)
txt(80,580,'CORTE HORIZONTAL A LA ALTURA H',10,INK,True)
# points
for px,py,lab in [(165,534,'S1'),(356,557,'S2')]:dot(px,py,lab)
arrow(515,603,473,491,BLUE);lines(444,627,'Frente plano',130,10,14)
arrow(504,450,360,557,ORANGE);lines(405,452,'Copia este canto trasero en otra tarjeta.',155,10,14,ORANGE)
lines(42,415,'En el contorno horizontal marca S1 y S2; sus centros están separados 38.1 mm. Fotografía el dibujo con una regla. Escribe HORIZONTAL y señala cuál extremo está junto al borde lateral.',528,10,15)
# thickness view simple side, front plastic and rear
c.setFillColor(PALE);c.setStrokeColor(INK);c.rect(75,211,54,130,fill=1,stroke=1)
c.setStrokeColor(ORANGE);c.setLineWidth(4);c.line(62,211,62,341);c.line(143,211,143,341);c.setLineWidth(1)
dim(62,360,143,360,'T',6);txt(48,193,'Frente',9);txt(130,193,'Atrás',9)
lines(199,346,'T1 y T2 = distancia del plano frontal del marco al punto trasero S1 o S2, en la dirección del tornillo.',350,11,16)
lines(199,290,'Puedes usar dos tarjetas como prolongación de las caras y leer la distancia con la regla. Mantenlas paralelas. Apoya la tarjeta frontal solo en el marco plástico, nunca en la imagen.',350,10,15)
field(201,222,'T1: en S1',145);field(397,222,'T2: en S2',145)
box(40,64,532,96,'Envíame este paquete y ya puedo modelar el primer ajuste','D, H, T1 y T2 en mm; los tres contornos (S1, S2 y horizontal); una foto trasera con las marcas y otra desde abajo con el soporte presentado. Si una medida no sale clara, déjala pendiente y fotografía cómo la intentaste medir.')
end()
#5
base(5,'Plantilla para imprimir','Tamaño real en papel Carta. Selecciona 100% o Tamaño real; sin Ajustar.')
lines(M,657,'Comprueba primero la línea de 50 mm con tu regla. Si no mide 50 mm, corrige la escala de impresión. Los demás dibujos de la guía son esquemas; esta plantilla sí está a escala 1:1.',530,10,15)
dim(64,584,64+50*MM,584,'50 mm',9)
# actual footprint template centred
x0=80;y0=413;sw=76.2*MM;sh=25.4*MM
c.setLineWidth(.8);c.setStrokeColor(INK);c.setDash(5,3);c.rect(x0,y0,sw,sh,fill=0,stroke=1);c.setDash()
for px,label in [(19.05,'S1'),(57.15,'S2')]:
 cx=x0+px*MM;cy=y0+12.7*MM
 c.setStrokeColor(ORANGE);c.circle(cx,cy,5*MM,fill=0,stroke=1);c.line(cx-7,cy,cx+7,cy);c.line(cx,cy-7,cx,cy+7);txt(cx-6,cy+20,label,10,ORANGE,True)
txt(x0,y0-18,'BORDE INFERIOR DEL MONITOR',9,BLUE,True)
arrow(388,449,296,449,BLUE);lines(395,477,'Centros de apoyo: 38.1 mm. Círculos: Ø 10 mm.',160,10,14)
dim(x0,y0-45,x0+sw,y0-45,'76.2 mm',7)
lines(40,312,'La plantilla representa el ancho de la mordaza y la posición nominal de los apoyos. Úsala solo si coincide con tu soporte impreso al 100%. No supone que el monitor tenga una esquina de esa forma.',530,10,15)
box(40,195,532,80,'Cómo usarla','Recorta el rectángulo. Presenta su borde inferior junto al borde inferior de la carcasa. Los círculos señalan los tornillos. Usa la pieza real para confirmar la altura H y las marcas; la plantilla no debe entrar a presión.')
txt(40,165,'Registro rápido',11,INK,True)
for x,y,t in [(40,140,'D ='),(312,140,'H ='),(40,88,'T1 ='),(312,88,'T2 =')]:field(x,y,t,230)
c.save()
# record defensible nominal values
(ROOT/'output/pdf/medidas_3mf.json').write_text(json.dumps({'source':'Basket_Phone_Mount_Project.3mf','unit':'mm','scale':1,'mount_bounds_size':[76.199997,107.3028412,94.3003234],'throat_nominal':50.8,'screw_centers_spacing':38.1,'screw_center_height_above_inner_shelf':12.7,'screw_tip_diameter_approx':9.966,'screw_overall_length':69.85,'screw_head_diameter_approx':19.05,'note':'Digital mesh dimensions; printed fit and monitor geometry unverified.'},indent=2))
print(OUT)
