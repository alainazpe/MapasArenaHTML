import os
import struct
import sys

def checkExisteCarpeta(carpeta):
    if(os.path.isdir(carpeta)):
        print("Carpeta con assets png detectada: " + carpeta)
    else:
        print("Falta la carpeta de assets png: " + carpeta)

# Check previo para ver si existen las carpetas con los assets en el directorio
checkExisteCarpeta("Ground")
checkExisteCarpeta("Walls")

#python vermapa.py <ficheromapa>

mapaDefault = 'mapa_1.map'
mapa = mapaDefault

# El mapa puede especificarse como primer argumento por linea de comandos
if(len(sys.argv) > 1):
    mapa = sys.argv[1]
else:
    print("Mapa no especificado, usando mapa default: " + mapa)

mapaHTML = mapa + ".html"

# Primero componemos el HTML, y luego abriremos
# el mapa para parsearlo e imprimirlo en HTML

# Empezamos a generar un lienzo HTML
cabecera = """
<html>
    <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
    <head>
    <meta charset="UTF-8">"""

# Algunos graficos de pared pueden tener una posicion desplazada, un margen extra
# por lo que mediante dw(top,left,bottom,right) lo posicionamos, en pixeles, donde deben situarse en el mapa

# Este movimiento sobre la posicion inicial del objeto suele ser a nivel general para todos los mapas, pero
# hay veces que debemos establecer la posicion especifica de un objeto en un mapa concreto

# dw(top,left,bottom,right)
class dw:
  def __init__(self, t=0,l=0,b=0,r=0):
    self.t = str(t)
    
    if (l == 0):
        self.l = "250%"
    else:
        self.l = str(l) + "px"
    self.b = str(b)
    self.r = str(r)

# Numero de assets de pared
wallP = 212 + 2

# Inicializamos un array con ese numero de elementos
aw = [0] * wallP

# Establecemos margen a cada pared que lo requiera
aw[0] = dw(3,163)
aw[1] = dw(3,144)
aw[2] = dw(-7,145)
aw[3] = dw(3,163)
aw[4] = dw(2,143)
aw[5] = dw(-7,145)
aw[6] = dw(4,145)
aw[7] = dw(4,163)
aw[8] = dw(-7,145)
aw[9] = dw(7,162)
aw[10] = dw(7,144)
aw[11] = dw(7,162)
aw[12] = dw(5,144)
aw[13] = dw(10,155)
aw[14] = dw(2,160)
aw[15] = dw(0,151)
aw[16] = dw(8,146)
aw[17] = dw(24,177)
aw[18] = dw(8,148)
aw[19] = dw(4,143)
aw[20] = dw(3,148)
aw[21] = dw(8,144)
aw[22] = dw(24,177)
aw[26] = dw(7,148)
aw[27] = dw(6,163)
aw[36] = dw(23,154)
aw[37] = dw(26,157)
aw[38] = dw(11,153)
aw[41] = dw(2,161)
aw[42] = dw(0,152)
aw[44] = dw(0,154)
aw[45] = dw(13,156)
aw[46] = dw(13)
aw[47] = dw(10)
aw[49] = dw(41,144)
aw[52] = dw(-13,146)
aw[53] = dw(45)
aw[54] = dw(26,152)
aw[55] = dw(50,150)
aw[56] = dw(32,153)
aw[57] = dw(-71,145)
aw[58] = dw(-104,145)
aw[59] = dw(-56,170)
aw[60] = dw(-56,156)
aw[61] = dw(-60,145)
aw[62] = dw(-52,147)
aw[63] = dw(14,154)
aw[64] = dw(24,165)
aw[65] = dw(-22,164)
aw[66] = dw(-26,165)
aw[67] = dw(20,144)
aw[68] = dw(17,165)
aw[70] = dw(15,155)
aw[72] = dw(-7,145)
aw[73] = dw(-59,150)
aw[74] = dw(54,146)
aw[75] = dw(66,146)
aw[77] = dw(5,173)
aw[78] = dw(-2,162)
aw[79] = dw(-7,178)
aw[80] = dw(33,152)
aw[81] = dw(32,139)
aw[83] = dw(0,147)
aw[84] = dw(4,148)
aw[106] = dw(27,155)
aw[107] = dw(11,154)
aw[108] = dw(-55,177)
aw[109] = dw(-55,146)
aw[110] = dw(12,165)
aw[113] = dw(-8,154)
aw[118] = dw(-10,146)
aw[119] = dw(28,162)
aw[126] = dw(6,237)
aw[127] = dw(27,116)
aw[128] = dw(22,205)
aw[129] = dw(37,113)
aw[130] = dw(14,125)
aw[133] = dw(50,160)
aw[134] = dw(48,163)

aw[136] = dw(57,145)
aw[137] = dw(53,144)
aw[138] = dw(58,145)
aw[135] = dw(48,160)
aw[136] = dw(57,145)
aw[139] = dw(59,173)
aw[140] = dw(53,159)

aw[141] = dw(58,157)
aw[142] = dw(52,157)
aw[143] = dw(65,155)

aw[144] = dw(53,145)
aw[145] = dw(53,154)
aw[146] = dw(57,145)
aw[147] = dw(53,145)
aw[149] = dw(64,199)
aw[150] = dw(63,178)
aw[151] = dw(70,180)
aw[152] = dw(14,179)
aw[154] = dw(21,152)
aw[155] = dw(23,157)
aw[157] = dw(12,172)
aw[158] = dw(-28,148)
aw[159] = dw(-28,174)
aw[160] = dw(-28,176)
aw[161] = dw(-29,176)
aw[162] = dw(-33,150)
aw[163] = dw(-33,150)
aw[164] = dw(-32,152)
aw[165] = dw(-34,146)

aw[166] = dw(-27,122)
aw[167] = dw(-26,146)
aw[168] = dw(-26,147)
aw[169] = dw(-27,147)


aw[170] = dw(-30,157)
aw[171] = dw(-34,158)
aw[172] = dw(-41,160)
aw[173] = dw(-34,154)
aw[174] = dw(-24,131)
aw[175] = dw(-28,155)
aw[176] = dw(-37,156)
aw[177] = dw(-28,155)
aw[178] = dw(-33,150)
aw[179] = dw(-33,150)
aw[180] = dw(-32,152)
aw[181] = dw(-34,146)
aw[182] = dw(0,128)
aw[184] = dw(1)
aw[183] = dw(1,153)
aw[185] = dw(0)
aw[186] = dw(-33,150)
aw[187] = dw(-33,150)
aw[188] = dw(-32,152)
aw[189] = dw(-34,146)
aw[190] = dw(-25,157)
aw[191] = dw(-24,182)
aw[192] = dw(-24,184)
aw[193] = dw(-25,184)
aw[194] = dw(23,154 )
aw[196] = dw(14,155)
aw[201] = dw(14,135)
aw[204] = dw(25,155)
aw[207] = dw(-32,144)
aw[208] = dw(-16,145)
aw[209] = dw(-33,143)
aw[210] = dw(-17,144)
aw[211] = dw(-16,152)
aw[212] =  dw(0,152)

# Escribimos en formato css los margenes y los almacenamos en el string marginAssets, para posteriormente
# ser añadidos al lienzo HTML

marginAssets = str("")

marginAssetsDefault = "margin: 0px 250% 0px 0px !important;"

# Definimos un estilo css para cada asset
# El array aw tiene este orden: Arriba | Derecha | Abajo | Izquierda 
# Si el tag img tiene atributo s, es suelo
# Si el tag img tiene atributo p, es pared

for w in range(wallP - 1):
    if not aw[w]:
        marginActual = marginAssetsDefault
    else:   
        marginActual = "margin: " +  aw[w].t + "px " +  aw[w].r + "px " +  aw[w].b + "px " +  aw[w].l + " !important;"
    
    marginAssets += "img[p='" + str(w) + "'] {" + marginActual + '}\n'

# Definimos el estilo css general, el cual tiene tambien los estilos css
# de los objetos con los margenes extra especificados arriba
estilo = """
        <style>
            * {
                margin: 0px;
            }
        
            body {
                position: absolute;
                left: -1950px;
                top: 17px;
            }
        
            .bloqueInicial {
                width: 32px;
                display: block;
            }
        
            #Walls img {
                border: none;
                z-index:200;
                
                width: auto;
                height: auto;
            }
        
            #Ground img {
            
                z-index: -1;
                height: 32px;
                width: 62px;
                }
        
            img {
                /* max-width: 62px;    height: 32px; */
                display: block;
                margin: 0px;
                image-rendering: pixelated;
                white-space: nowrap;
                position: absolute;
                
            }
        
            #Ground {
                width: 8032px;
                height: 4016px;
            }
        
            #PJs {
                width: 8032px;
                height: 4016px;
                position: absolute;
                top: 0px;
                left: 0px;
                image-rendering: pixelated;
                white-space: nowrap;
            }
        
            #Walls {
                width: 8032px;
                height: 4016px;
                position: absolute;
                top: -53px;
                z-index: 999;
                left: -145px;
            }
        
        
            #Ground div,
            #Walls div {
        
                width: 62px;
                height: 32px;
                margin: 0;
                position: relative;
                float: left;
            }\n\n""" + marginAssets + """
        
            .w1 {
                border: none;
            }
        
            #Ground div {
        
                width: 62px;
                height: 32px;
                margin: 0;
                position: relative;
                float: left;
            }
        
            #Ground div:nth-child(odd) {}
        
            #Ground div:nth-child(even) {}
        </style>
    </head>
    <body>"""

# Codigo JS que utilizara el HTML para procesar los objetos y suelos del mapa

codigojs = """
        <script>
            mapa = '""" + mapa + """';

            // Inicializamos la posicion de cada sprite
            sumary = 32;
            posy = -32;
            sumarx = 16;
            posx = -16;

            function ordenDivsPosicionarObjs(node,setPosition) {
                var emptyDiv = document.createElement('div');
                node.appendChild(emptyDiv);
                if (node != null) {
                    var parentNode = node.parentNode, nextSibling = node.nextSibling,
                    frag = node.ownerDocument.createDocumentFragment();
                    parentNode.removeChild(node);

                    while(node.lastChild){
                        frag.appendChild(node.lastChild);

                        if (node.lastChild != null){
                            sumary = 32;
                            posy = -32;
                            sumarx = 16;
                            posx = -16;
                            previoWalls = false
                            element = node.lastChild
                            for (j = 0; j < element.children.length; j++) {
                                var child = element.children[j];

                                // Si en el bucle anterior habia pared, posiciona este sprite bien
                                if(previoWalls){
                                    posx = posx + sumarx 
                                    posy = posy + sumary  
                                    previoWalls = false
                                } 
                                
                                actualSprite = 'Ground'
                                actualEnlace = child.getAttribute("s");

                                if(child.hasAttribute("p")){
                                    posx = posx - sumarx 
                                    posy = posy - sumary
                                    previoWalls = true
                                    actualSprite = 'Walls'
                                    actualEnlace = child.getAttribute("p");
                                } 
                            
                                if (setPosition){
                                    child.setAttribute('src', `${actualSprite}\\\\sprite_${actualEnlace}.png`);
                                    
                                }

                                child.style.left = posy + "px";

                                child.style.top = posx + "px";

                                if(actualSprite != 'Walls' ){
                                    if (setPosition){
                                        posx = posx + sumarx
                                        posy = posy + sumary 
                                    }
                                } 
                            }
                        }
                    }

                    node.appendChild(frag);
                    parentNode.insertBefore(node, nextSibling);
                    node.removeChild(emptyDiv);
                    return node;
                }
            }


            actMarginTop = 0
            actMarginLeft = 0

            function moveFirstNChildrenToEnd(container) {

                // Allow passing a selector string or a DOM element
                const div =
                typeof container === "string"
                ? document.querySelector(container)
                : container;

                if (!div) return;

                n =  parseInt(container.slice(-1)) + 2;

                if (container.length > 3)  {
                    n =  parseInt(container.slice(-2)) + 2;
                }

                console.log(container + " mover " + n)

                div.style.setProperty('z-index', n-2);

                div.style.setProperty('left', actMarginLeft+'px', ''); // 'important');
                div.style.setProperty('top', actMarginTop+'px', ''); // 'important');
                //div.style.setProperty('position', 'relative');
                actMarginLeft = actMarginLeft + 31;
                actMarginTop = actMarginTop + 16
                const children = Array.from(div.children);

                numActualChildren = 0
                numTotalChildren = 0
                nopaso = true

                children.forEach(child => {

                    if( numActualChildren <= n){
                        numTotalChildren++;
                    }

                    if( child.hasAttribute("s")  && numActualChildren <= n){

                        numActualChildren++;

                    } 

                    if(  child.hasAttribute("s")  && numActualChildren > n){

                        nopaso = false

                    } 

                    if(  child.hasAttribute("p")  && numActualChildren >= n && nopaso){

                        numTotalChildren++;

                    } 

                });


                const childrenConVallas = Array.from(div.children).slice(0,numTotalChildren);

                childrenConVallas.forEach(child => {

                    div.appendChild(child); // moving, not cloning

                });

            }

            function moveAllChildrenToEnd(str,cantidad) {
                for (let i = 0; i<cantidad;i++){
                    moveFirstNChildrenToEnd(str + i);
                }
            }

            function renameChildrensID(el,idInicial,idFinal,cantidad) {
                for (let i = 0; i<cantidad;i++){
                    el.querySelector('#' + idInicial + i).id = idFinal + i;
                }
            }

            function makeDraggable(img) {
                let startX, startY;          // Mouse position when the drag starts
                let origMarginLeft, origMarginTop; // Initial margin values

                img.addEventListener('mousedown', function (e) {

                    e.preventDefault();  // Prevent default image dragging
                    if (img !== null && img.getAttribute("p") !== null){
                    img.setAttribute("namez",img.getAttribute("p"));
                    }
                    startX = e.clientX;
                    startY = e.clientY;
                    // Only react to leftmouse button

                    if (e.button !== 0) return;


                    // Record the image's current margins (in pixels)
                    const style = window.getComputedStyle(img);
                    origMarginLeft = parseFloat(style.marginLeft) || 0;
                    origMarginTop  = parseFloat(style.marginTop)  || 0;

                    // Add handlers for moving and releasing
                    document.addEventListener('mousemove', onMove);
                    document.addEventListener('mouseup', onRelease);
                });

                //onmousemove = function(e){console.log("mouse location:", e.clientX, e.clientY)}

                moved = false
                function onMove(e) {
                    const dx = e.clientX - startX;  // horizontal distance moved
                    const dy = e.clientY - startY;  // vertical distance moved
                    img.style.setProperty('opacity', 0.5, 'important');

                    zx=origMarginLeft+dx
                    zy=origMarginTop+dy

                    document.addEventListener('keydown', function(event) {
                        if (event.key === 'Escape') {
                            document.removeEventListener('mousemove', onMove);
                            document.removeEventListener('mouseup',   onRelease);
                            img.style.setProperty('margin-left', origMarginLeft+'px', 'important');
                            img.style.setProperty('margin-top', origMarginTop+'px', 'important');
                            img.style.setProperty('opacity', 1, 'important');
                            moved = false
                        }
                    }) 

                    img.style.setProperty('margin-left', zx+'px', 'important');
                    img.style.setProperty('margin-top', zy+'px', 'important');
                    moved = true

                }

                function onRelease(e) {
                    document.removeEventListener('mousemove', onMove);
                    document.removeEventListener('mouseup', onRelease);
                    
                    img.style.setProperty('opacity', 1, 'important');

                    if (moved) {
                        if (img !== null && img.getAttribute("namez") !== null) {
                         actualName = img.getAttribute("namez");   
                            img.removeAttribute("namez");
                        }
                        moved = false
                                           

                        // Final margins are already set by onMove

                        console.log(`aw[${actualName}] = dw(${zy},${zx})`);
                    }
                }

            }

            newKeyframes = function (pj, name, start, frames, height) {

                pxstart = height * start
                pxend = pxstart + (height * frames)
                fullname = pj + "_" + name

                document.getElementsByTagName("style")[0].append(
                `@keyframes ${fullname} {
                0% {
                    background-position: 0 -${pxstart}px;
                }
                /* Use height of image here as y position */
                100% {
                    background-position: 0 -${pxend}px;
                }
                }`);
            };


            generarAnims = function (PJ, height) {

                newKeyframes(PJ, 'r60', 0, 10, height)
                newKeyframes(PJ, 'r45', 17, 10, height)
                newKeyframes(PJ, 'r30', 34, 10, height)
                newKeyframes(PJ, 'r0', 51, 10, height)
                newKeyframes(PJ, 'r-30', 68, 10, height)
                newKeyframes(PJ, 'r-45', 85, 10, height)
                newKeyframes(PJ, 'r-60', 102, 10, height)
                newKeyframes(PJ, 'r-90', 119, 10, height)

                newKeyframes(PJ, 'v60', 11, 2, height)
                newKeyframes(PJ, 'v45', 29, 2, height)
                newKeyframes(PJ, 'v30', 45, 2, height)
                newKeyframes(PJ, 'v0', 62, 2, height)
                newKeyframes(PJ, 'v-30', 79, 2, height)
                newKeyframes(PJ, 'v-45', 96, 2, height)
                newKeyframes(PJ, 'v-60', 113, 2, height)
                newKeyframes(PJ, 'v-90', 130, 2, height)

                newKeyframes(PJ, 'c60', 13, 4, height)
                newKeyframes(PJ, 'c45', 31, 4, height)
                newKeyframes(PJ, 'c30', 47, 4, height)
                newKeyframes(PJ, 'c0', 64, 4, height)
                newKeyframes(PJ, 'c-30', 81, 4, height)
                newKeyframes(PJ, 'c-45', 98, 4, height)
                newKeyframes(PJ, 'c-60', 115, 4, height)
                newKeyframes(PJ, 'c-90', 132, 4, height)

            }

            margen = 0;

            spawnPJ = function (PJ) {

                div = document.createElement("div");
                div.setAttribute("class", PJ + " PJ")
                margen += 50
                div.style.marginLeft = margen + 'px';
                document.getElementById('PJs').append(div);

            }

            generarPJ = function (PJ, width, height, type = 0, anim = 0) {

                animduration = 1;
                animframes = 10;

                if (anim == 0) {
                    anim = PJ + '_v-90';
                    animduration = 2;
                    animframes = 2;
                }


                if (type == 0) {
                    type = 'npc';
                }

                barra = "/";

                document.getElementsByTagName("style")[0].append(`.${PJ} {` + 
                `z-index:63;
                width: ` + width + `px;
                height: ` + height + `px;
                position: absolute;
                transform: translate(-50%, -50%);
                left: 50%;
                top: 50%;
                background: url(prefab` + barra + type + barra + PJ + barra + PJ + `.png);
                /*Steps should be equal to number of frames*/
                animation: ${anim} ${animduration}s steps(${animframes}) infinite;
                }`);

                generarAnims(PJ, height);

                spawnPJ(PJ);

            }

            document.addEventListener("DOMContentLoaded", function () {

                document.body.style.zoom = 100 / window.devicePixelRatio + '%'

                Todo = document.getElementById('Todo');
               
                numElementosCapa = Todo.childElementCount;

                moveAllChildrenToEnd("#T",numElementosCapa);

                // Movemos los dos ultimos tiles al final
                ultimosElementos = Todo.lastChild.id;
         
                ultimosElementos = Todo.querySelectorAll('#'+ultimosElementos + ' img')
     
                ultimosElementos.forEach(i => {   Todo.firstChild.prepend(i);  });

                // Posicionamos todos los tiles
                ordenDivsPosicionarObjs(Todo, 1);
                            
                // Creamos los elementos en el DOM
                Ground = document.createElement("div"); 
                Walls = document.createElement("div");
                PJs = document.createElement("div");

                Ground.id = "Ground";
                Walls.id = "Walls";
                PJs.id = "PJs";
                
                Walls.innerHTML = Todo.innerHTML;
                Ground.innerHTML = Todo.innerHTML;

                Todo.remove();
                paredesGround = Ground.querySelectorAll('#Ground div img[p]');

                suelosParedes = Walls.querySelectorAll('#Walls div img[s]');

                paredesGround.forEach(p => p.remove()); 
                suelosParedes.forEach(s => s.remove());
                
                Todo.remove();

                renameChildrensID(Ground,'T','G',numElementosCapa)
                renameChildrensID(Walls,'T','W',numElementosCapa)
                
                document.body.appendChild(Ground)
                document.body.appendChild(Walls)
                document.body.appendChild(PJs)

                document.querySelectorAll('img').forEach(img => {
                    img.addEventListener('click', function () {
                        const parent = this.parentElement;
                        const children = Array.from(parent.children);
                        const index = children.indexOf(this); // 0-based

                        console.log('', parent.id, ', num: ', index + 1);
                    });
                });

		// Aquí podemos spawnear alguno de los 10 NPC (Personajes no jugables)
		// Ejemplo

                // generarPJ('NombreDelNPC', 49, 69)
           
		// Codigo sin testear: PJs dragables
                // PJs.querySelectorAll('PJs').forEach(makeDraggable);

                // Cada img pasa a ser arrastrable
                document.querySelectorAll('img').forEach(makeDraggable);
            });
 
        </script>"""

# Guardamos el lienzo HTML

layer0 = cabecera

layer0 += (str(codigojs))
layer0 += (estilo)

# Parseamos el mapa

print("Abrimos fichero del mapa: " + mapa)

with open(mapa,'rb') as f:
    data = f.read()

print("Parseando " + mapa)

# Inicializamos variables
saltoLinea = str("")	
capa = "Todo"
capaSmall = "T"

imgs = "<img s='"
comillas = "'"
title = " title='"
end3 = "/>"

# Imprimimos el div que contiene dentro los divs de filas de sprites
inicio = "<div id='" +   capa + "'>" + saltoLinea
fin = saltoLinea + "</div>" + saltoLinea + "</div>"

# suelos
layer0 += (str(inicio))

# Imprimimos el div id=Todos, el cual contendrá varios divs, los cuales a su vez
# tienen dentro los sprites de suelos y paredes

z = 1
bucles = 0

# Cada cuantos bytes se cortan la fila de tiles
salto = 254

layer0 += (str("<div id='" + capaSmall + str(bucles) + "'>" + saltoLinea))

# Numero de filas de tiles
bucles = 1

# Recorremos los bytes del fichero de tamaño fijo
sizeCapa = len(data)//(4*2)   # 2 layers

# Recorremos el fichero del mapa
for i in range(sizeCapa):
    z = z + 1
    offset = i*4
    idSuelo, idParedAdyacente = struct.unpack('<BB', data[offset:offset+2])
    if (z == salto  and len(sys.argv) > 1):
         # Se cierra fila de tiles actual y vamos a la siguiente
         layer0 += (str("</div>" + saltoLinea + "<div id='" + capaSmall + str(bucles) + "'>" + saltoLinea))
         z = 0
         bucles = bucles + 1

    addWall = ''
    # Si el suelo tiene una pared que iria situada encima, la guardamos en la variable addWall
    if (idParedAdyacente != 0):
        addWall = str("<img p='" + str(idParedAdyacente-1) + "'/>")

    # Imprimimos el tile del suelo junto con la pared
    layer0 += ((str(imgs) + str(idSuelo)+ str(comillas) + str(end3) + str(addWall) + "\n"))

layer0 += ((str(fin)))
layer0 += (str("</body>" + saltoLinea + "</html>"))

# Eliminamos el mapa HTML si ya existe
if os.path.exists(mapaHTML):
        print("Eliminamos el lienzo HTML del mapa ya existente: " + mapaHTML)
        os.remove(mapaHTML)

# Creamos el fichero HTML final
f = open(mapaHTML, "x")

with open(mapaHTML, "w") as f:
  f.write(layer0)
  print(mapaHTML + " guardado")