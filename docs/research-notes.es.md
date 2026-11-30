# Monitor y adaptador de esquina inferior derecha

Fecha: 2026-11-06. Derecha e inferior se entienden mirando la pantalla de frente.

## Identificación local

`system_profiler SPDisplaysDataType` detecta un único monitor activo llamado
`LS32CG51x`, conectado al Apple M4, con 2560 × 1440 píxeles y frecuencia actual
de 120 Hz. `ioreg -lw0` confirma fabricante `SAM`, nombre EDID `LS32CG51x`,
ProductID 29438 y frecuencia máxima de 165 Hz.

Corresponde a la familia Samsung Odyssey G5 G51C de 32 pulgadas / S32CG510.
El EDID no proporciona el sufijo comercial regional completo. No se puede
afirmar que la unidad sea LS32CG510ELXZX sin consultar su etiqueta.

Samsung México documenta LS32CG510ELXZX como Odyssey G5 G51C de 32 pulgadas:
https://www.samsung.com/mx/support/model/LS32CG510ELXZX/

## Medidas publicadas de la familia

Samsung España, variante S32CG510EU:
https://www.samsung.com/es/monitors/gaming/odyssey-g5-g51c-32-inch-165hz-freesync-qhd-ls32cg510euxen/

- Sin base: 719.2 × 434.8 × 93.7 mm (ancho × alto × profundidad máxima).
- Con base: 719.2 × 597.4 × 248.8 mm.
- Montaje VESA: 100 × 100 mm.
- Pantalla plana; esto no implica que la carcasa trasera sea plana.

Estas dimensiones son generales. Los 93.7 mm NO son el espesor local de la
esquina. No permiten calcular radios, pendientes, relieves, holguras ni
posición de ventilas de esa zona.

## Búsqueda de modelos y adaptadores

Se buscaron LS32CG51, S32CG51, S32CG510, G51C y Odyssey G5, combinados con
STL, STEP, CAD, mechanical drawing, corner adapter, clamp adapter,
rounded back, wedge y flat clamp. También se hicieron consultas dirigidas
a Printables, MakerWorld y GrabCAD y se revisaron resultados de Cults,
Thingiverse y agregadores. La búsqueda fue mediante índices web; no
equivale a inspeccionar todos los archivos privados o no indexados.

No se encontró un STL específico verificable para aplanar la esquina
inferior derecha de este modelo, ni un CAD/escaneo dimensional verificable
de su carcasa. Esto no demuestra que no exista alguno no indexado.

Antecedente funcional más cercano:
https://cults3d.com/en/3d-model/gadget/lightbar-adapter-for-curved-monitor

El autor TruForge ofrece un STL para Samsung C32JG56 y Quntis PRO+.
Compensa la geometría para una mordaza de lámpara en otra zona y otro
monitor. No se ha descargado, medido ni probado; no es compatible
confirmado con el G51C ni con esta esquina.

Otros resultados correspondían a soportes VESA, repisas o alineadores
de monitores. No resuelven el contacto local solicitado.

## Datos pendientes para diseñar la pieza final

1. Confirmar el código de la etiqueta, si se requiere identificar la
   variante regional completa.
2. Ver la mordaza existente y cómo abraza la esquina: delante/atrás,
   borde inferior o borde lateral. Confirmar qué superficie debe quedar plana.
3. Apertura máxima de la mordaza, profundidad de inserción y tamaño
   de las dos zonas de apoyo; posición y diámetro del tornillo/patín.
4. Espesor y perfil reales de la carcasa en la zona ocupada. Una foto
   lateral y otra inferior con regla ayudan a planear la medición;
   no sustituyen una medición de contacto precisa de una doble curvatura.
5. Dimensiones de la zona plana deseada y posición respecto de ambos bordes.

Puede medirse el espesor desde una referencia frontal rígida, siempre
apoyada en el marco plástico, en una cuadrícula sobre la huella de la pieza.
Anotar coordenadas y espesores en mm. La malla de medición debe ser más
densa donde cambie la pendiente o haya escalones. No asumir una curva
esférica o cilíndrica a partir de una sola medida.

## Estado de los archivos CAD

No se ha generado un adaptador final ni un STL de ajuste: falta la
geometría local y la interfaz de la mordaza. Exportar uno ahora implicaría
inventar las dimensiones que determinan su funcionamiento.

Formato editable previsto: OpenSCAD (.scad), sujeto a confirmar que
«OpenCAD» se refiere a OpenSCAD. También es posible preparar FreeCAD
(.FCStd) si ese es el programa que se desea.

## Ampliación de búsqueda: sin mediciones del usuario

El usuario confirma que la mordaza abraza un poco el frente y aprieta
desde atrás; describe una zona de presión de aproximadamente 60 mm.
No ha confirmado que 60 mm sea la apertura máxima. Solicita resolverlo
solo con información de internet y no quiere medir.

Se ampliaron las búsquedas a S32CG512/LS32CG512 y formatos STEP, IGES,
SLDPRT, OBJ, BLEND, GLB, DWG, guías de reparación y consultas de planos
en inglés, coreano y ruso. No se encontró geometría dimensional
verificable de la esquina del monitor conectado.

### Recreación de Keith Julian

https://keithjulian3d.artstation.com/projects/xDagvO
https://www.artstation.com/artwork/xDagvO

El autor describe una recreación de un Samsung Odyssey G5 a escala 1:1,
de aproximadamente 60 000 triángulos, para recrear su escritorio.
La descripción no identifica G51C/S32CG510 y no se encontró una descarga
del modelo en la página consultada. No se ha podido verificar que
corresponda al monitor conectado, ni su precisión local de fabricación.

### Modelo descargable de otra variante

https://www.cgtrader.com/3d-models/electronics/other/32-inch-odyssey-g5-g50d-qhd-180hz-gaming-monitor

Modelo comercial del G50D de 180 Hz, con STL/OBJ/FBX y otros formatos.
El autor lo orienta a visualización y lo marca como no imprimible.
Es otro modelo de monitor, por lo que su carcasa no es una base
dimensional válida para este adaptador. No se compró ni descargó.

### Guía oficial de reparación G51C

https://www.samsung.com/ca/support/model/LS32CG512ENXZA/

Desde esta página se descargó G51C_Repair_Guide.pdf, conservado junto
a este informe. Samsung lo publica para la variante S32CG512EN.
La portada describe modelo base LS27CG510ENXZA y modelos aplicables
LS**CG510ENXZA. Las páginas PDF 10–12 (secciones 2-1, 2-2 y 2-3)
se renderizaron e inspeccionaron: contienen fotos de la carcasa,
incluido un acercamiento a una esquina inferior, pero no cotas ni
radios de esa superficie. Las fotos no constituyen un plano a escala
y no se deben convertir en una curva exacta del monitor de 32 pulgadas.

### Consecuencia para el diseño

Con las fuentes localizadas no se puede construir honestamente una
cuña rígida de ajuste exacto al S32CG51x. La alternativa sin medir
sería un adaptador universal con apoyos regulables o una interfaz
moldeable, cuya adaptación se haga al montarlo. Esa alternativa
requiere diseño y comprobación funcional propios y no equivale a
haber obtenido las medidas exactas del monitor.
