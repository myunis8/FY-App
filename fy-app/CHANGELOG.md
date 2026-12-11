# Cambios

El formato es una línea por cambio, agrupadas por versión.
`contrato` indica la versión del esquema de `obra.json`.

## Sin publicar

- Materiales típicos rediseñado: subcategorías (se proponen solas para lo que ya estaba), arrastrar y soltar para
  ordenar o mover, alta de varias medidas de una vez, variantes, carga de compras al stock desde la misma pantalla,
  precio y cantidad del stock a la vista, guardado automático y Deshacer.
- Ganancia de materiales por obra y por mes (Estadísticas): precio cobrado menos costo de reposición, más los
  sobrantes de la obra. La Lista de materiales de cada obra muestra lo usado del stock, permite cargar el precio
  cobrado y generar el PDF para el cliente. Un sobrante ahora puede llevar precio de referencia (también desde
  FY Manager Lite) sin cambiar el último precio de compra.

- **Home: "Ocultar finalizadas"**, marcado por defecto, esconde las obras en estado Realizado.
- **Stock y Estadísticas:** el botón "Inicio" pasa a ser "Volver", en naranja. El PDF de materiales utilizados se
  movió junto a "Importar compra" para que se vea.
- **Stock actual agrupado por categoría.** Cada categoría es una sección que se abre al tocarla y muestra de entrada
  cuántos ítems tiene, cuántos están en bajo stock y cuánto vale. Tiene buscador (abre solo las categorías con
  coincidencias), botones "Abrir todas" / "Cerrar todas", y recuerda lo que quedó abierto.
- **Home más ordenado.** Los botones de la barra superior se reducen a Sincronizar, Historial, Ajustes y Nueva obra.
  En "Ajustes" quedan la lista de mano de obra, la lista de materiales típicos y la configuración de conexión y
  empresa. Stock y Estadísticas pasan a ser paneles del home que se tocan para abrir el módulo: Stock muestra el
  valor del stock, cuántos ítems están en bajo stock y el valor por categoría; Estadísticas muestra el promedio
  de $/hora y un gráfico de barras por obra.
- **Stock: alerta de bajo stock por ítem.** Cada ítem tiene su propio mínimo (columna "Mínimo (alerta)"); al llegar
  a esa cantidad o menos se marca como bajo stock. Vacío = sin alerta.
- **Stock: PDF de materiales utilizados.** Detalle para el cliente con los consumos de stock (filtrables por obra y
  fechas), con precio de lista editable y un recargo (general y por línea). El cliente ve sólo el precio final.
- **Materiales típicos: ventana para agregar y editar ítems.** "Agregar ítem" abre una ventana con nombre, categoría
  (se elige de la lista o se crea una nueva ahí mismo), unidad de medida, precio estimado y link de referencia, y
  guarda al aceptar. Cada fila tiene un botón ✎ para editar el ítem en la misma ventana. Las categorías propias ya
  no figuran como "sin catalogar".
- **Stock propio: "Importar compra".** Botón en el menú de movimiento: se pega el texto que arma un artifact
  mediador (JSON `fy-compra`, con un prompt para armarlo que se copia desde el mismo botón) y se cargan de una vez
  todos los productos de la compra como reposiciones, cada uno con su precio unitario. Antes de importar hay una
  tabla para revisar y corregir cantidad, precio y a qué ítem de Materiales típicos corresponde (se reconoce solo
  por nombre; también se puede crear el ítem nuevo o omitir la línea), con el total para comparar con la factura y
  aviso si la unidad de la compra no es la del stock. Se recuerda la equivalencia de nombres (`alias` en
  `stock.json`) para la próxima compra, y una misma compra no se puede importar dos veces.

## 1.15.0 — Jornadas y gastos, estadística por hora, rollos usados, FY Manager Lite 1.1.1

`contrato`: sin cambios incompatibles; `obra.json` suma las claves opcionales `jornadas` y `rollosUsados`
(vacías por defecto; las obras viejas no se tocan).

- **Jornadas y gastos por obra** (módulo nuevo en cada obra, `jornadas.html`): se carga cada jornada con la
  cantidad de personas y las horas de cada una (por defecto "todos trabajaron las mismas horas"), los gastos del
  día (almuerzo, combustible, yerba, peajes, insumos, otro) con entre cuántas personas se dividen (por defecto
  todas) y una nota. La obra suma `jornadas` y `rollosUsados` en `obra.json` (vacíos por defecto; obras viejas
  intactas).
- **Estadística por hora:** sin ningún costo por hora cargado a mano. Cuando la obra está pagada:
  *(cobrado − gastos) ÷ horas-hombre* = lo que quedó por hora trabajada (provisorio mientras no esté pagada).
  Página **Estadísticas de obras** (botón en el inicio) para comparar entre obras, con el promedio ponderado de
  las pagadas.
- **Rollos de cable usados:** un contador por tipo de cable (sección + color/función: 1,5 mm² fase, neutro,
  retorno blanco...) con botones − / + para sumar cada rollo terminado, comparado con lo que estimó Routeo
  (rollo = 100 m).
- **Cable de retorno:** el retorno simple y el combinado son sólo una diferencia gráfica de Routeo; para
  comprar y contar rollos (Lista de materiales, cómputo de Routeo y rollos usados) ahora es un único tipo,
  "Blanco (retorno)". El dibujo de Routeo no cambia.
- Gastos: se quitó la categoría "Yerba y mate" (se carga como "Otro"; los que ya tuvieran esa categoría
  pasan a "Otro").
- **FY Manager Lite 1.1.0 / 1.1.1:** carga de jornadas desde el celular (en el detalle de cada obra: personas, horas
  iguales o por persona, gastos con "dividir entre"). Cada jornada va a su archivo
  `obras/<id>/jornadas_movil/<id>.json`; al sincronizar, la PC las ingresa a la obra, las saca de la bandeja y
  publica `obras/<id>/jornadas.json` para que el celular vea la lista al día. Los rollos de cable se cargan sólo
  en la PC.
- **FY Manager Lite 1.0.2:** en una obra, tocar el cuadro de un documento lo abre (ya no hay botón "Ver");
  a la derecha queda un botón con el símbolo de descarga.
- **FY Manager Lite 1.0.1:** logo nuevo (sin fondo, PNG transparente) en la pantalla de conexión y en
  Configuración, y como ícono de la app (sobre el fondo oscuro, con margen para el recorte circular de
  Android; los íconos pasan a servir también como "maskable"). Si ya la tenías en la pantalla de inicio,
  hay que borrar el acceso directo y volver a agregarlo para que tome el ícono nuevo.

## 1.14.0 — Automatizaciones, Stock propio, FY Manager Lite (celular), Tablero y Routeo

`contrato`: sin cambios incompatibles; `obra.json` suma la clave opcional `automatizaciones`
(vacía por defecto). El stock propio es global (`stock.json`), no va dentro de las obras.

- **Tablero:** la grilla de ruteo es mucho más fina y está alineada con los pines de cada
  térmica; los cables que comparten tramo se escalonan por orden de creación; ahora sólo el
  cuerpo de cada térmica bloquea el ruteo (el hueco entre dos térmicas sí se puede usar --
  corrige lo dicho en 1.13.0 sobre el riel completo); más espacio para rutear arriba y abajo
  de los rieles; el diferencial y el protector de tensión usan los mismos tornillos que la
  térmica y la lectura del protector queda dentro de su recuadro.
- **PDF del tablero:** se dibuja con la misma geometría del editor, así que pines, caños,
  peines, conectores y cables van donde corresponde.
- **Circuitos:** una caja con varias llaves es un solo marcador, con un menú para asignar cada
  tecla a su circuito (una caja puede quedar repartida entre circuitos); las descripciones de
  los circuitos nuevos arrancan con la base del tipo (IUG "Iluminación", TUG
  "Tomacorrientes", TUE "Tomas de Uso Especial"...). Revisor: se cargan varias teclas por caja
  escribiéndolas separadas por `,` o `-`; el extractor también separa las rotuladas así.
- **Presupuesto:** botón "Actualizar a precios de hoy" (vuelve a tomar de la lista de precios
  las líneas que vienen de ella).
- **Routeo:** una caja compartida entre circuitos lleva una nota que avisa que tienen que
  llegar los caños de todos.
- **Celular -- FY Manager Lite 1.0.0 (página `docs/index.html`)**: una página estática, sin datos ni claves, que se
  abre desde GitHub Pages y lee/escribe directo en el repositorio privado de obras con un
  token que se pega una vez en el celular (queda en ese navegador). *Obras*: sólo
  consulta y descarga de PDF (resumen, plano y PDF publicados). *Stock*: se ven los
  saldos y se pueden agregar movimientos. Cada movimiento del celular va a su propio
  archivo `stock/movil/<id>.json` (nunca chocan con la PC); al sincronizar, la PC los
  ingresa a su stock, los borra de esa bandeja y publica `stock/estado.json` (catálogo +
  movimientos) para que el celular lo lea. Botón "Sincronizar con el celular" en Stock;
  "Sincronizar" del inicio también lo hace.
- Celular: apartado **Configuración** (engranaje): nombre de usuario, instrucciones para ponerla
  en la pantalla de inicio (Android e iPhone), cambiar el token y desconectar. Con ícono y manifiesto
  para instalarla como app. **Sin nombre no se puede cargar nada** (el nombre es obligatorio al conectar,
  y una sesión sin nombre arranca en Configuración con el botón de nuevo movimiento bloqueado).
- En el celular se elige **quién sos** (lista con los nombres ya usados, o uno nuevo): queda en
  cada movimiento de stock (`creadoPor`) y la PC lo muestra con "desde el celular".
- La página del celular se llama **FY Manager Lite** y tiene versión propia (1.0.0, visible en
  Configuración), independiente de la del programa.
- Al **subir una obra** se publican además sus PDF de consulta (`obras/<id>/pdf/`:
  presupuesto, informe general, lista de materiales y tableros), compactados (pasan de
  ~19 MB a ~1,5 MB) y sólo si su contenido cambió.
- Stock: el ítem se elige de una lista desplegable de Materiales típicos (también se
  filtra escribiendo), sin tipearlo entero.
- **Stock propio** (módulo global, no por obra; botón "Movimiento de stock" en el
  inicio): material guardado para imprevistos de obra. Se cargan movimientos de
  *reposición* (compra o sobrante) y de *consumo*, sobre los ítems de la lista de
  materiales, con fecha, cantidad (con decimales: media bobina, 12,5 m), precio,
  obra y nota opcionales. El stock se calcula siempre de los movimientos. Costo =
  último precio de reposición: sin precio cargado se usa el último, y si no hay
  ninguno queda marcado "falta precio" (nunca es un error; se completa después
  desde la tabla). Un sobrante no cambia el último precio. La lista de materiales
  de las obras NO toca el stock. Se guarda en `stock.json` (junto a `precios.json`).
- **Routeo:** el clic derecho con cualquier herramienta activa vuelve a
  "Seleccionar" (arrastrar con el derecho sigue desplazando el plano); las
  etiquetas de cajas y la longitud de los caños arrancan desmarcadas.
- **Módulo nuevo: Automatizaciones** (primera versión: bomba de agua monofásica con
  tanque y cisterna). Se cargan sólo parámetros (corriente de chapa, tensión de
  comando 24/220 V, con o sin cisterna, selector MAN-0-AUTO, pilotos, térmico o
  guardamotor, distancias) y el programa deriva: esquemas de potencia y de
  comando, lista de componentes (con el criterio de cada uno: requisito
  normativo / buena práctica / decisión de diseño), cables y caída de tensión,
  notas de conexión, pruebas y un informe PDF. Nada derivado se guarda: se
  recalcula con las tablas de selección de `app/automatizaciones.py`, que son
  reglas de diseño del programa y hay que revisarlas antes de usarlas en obra.
  `obra.json` suma la clave `automatizaciones` (vacía por defecto; las obras
  viejas no se tocan). Todavía no entra a Presupuesto/Materiales/Routeo.
- **Routeo: herramienta "Tramo directo (recto)"** (tecla D): une un punto A con
  un punto B en línea recta, sin codos a 90°; los clics en el vacío agregan
  quiebres libres. La herramienta "Tramo de caño" sigue siendo en escuadra.
- **Caja octogonal: 8 caños, uno por cada lado.** Cada caño se engancha al
  lado que mira hacia donde va (pasos de 45°), sin repetir lado mientras haya
  uno libre; se puede fijar a mano desde el panel del tramo. El tope por
  defecto de caños por octogonal pasa de 4 a 8 (los proyectos guardados que
  tenían el 4 de antes se actualizan a 8; se puede cambiar en Reglas).

## 1.13.0 — Tablero: caños centrados, grilla de ruteo, bornera de 6 bornes

- **Los caños quedan centrados**, arriba y abajo, y se recentran solos cada
  vez que se agrega, se quita o se reordena uno -- antes quedaban pegados
  al margen izquierdo. El arrastre para cambiar el orden entre ellos ya
  existía; sigue andando igual sobre la nueva posición centrada.
- **Grilla de ruteo**: mientras se traza un cable a mano, se ve una grilla
  punteada tenue (al paso de la distancia entre los dos pines de una
  térmica bipolar) y una guía de eje vertical/horizontal gris punteada que
  sigue al cursor, para ayudar a alinear el trazo a simple vista. Los
  puntos intermedios que se tocan a mano ajustan a esa grilla; los
  extremos (pin, caño, peine, conector) siguen siendo exactos.
- **El bloqueo de "no pasar por encima de otra térmica" ahora cubre todo
  el riel**, no sólo el cuerpo de cada dispositivo puntual -- ni siquiera
  el hueco vacío entre dos térmicas sirve de paso; sólo la columna de la
  propia térmica de origen o destino de esa conexión queda libre. Así el
  cable siempre se ve, nunca corre "por debajo" del riel.
- **Bug corregido: a la bornera de tierra le faltaban 5 bornes.** El dibujo
  siempre mostró 6 terminales a tornillo, pero sólo el primero aceptaba
  una conexión -- los otros cinco no servían para nada. Ahora los 6 son
  puntos de conexión válidos, todos del mismo bus de tierra.
- Renombrado: la franja de caños ya no dice "Entradas de caño"/"Salidas de
  caño" (un caño de cualquier lado puede ser acometida, circuito o
  jabalina, no hay una dirección fija) -- ahora dice "Conexiones de caño"
  en los dos lados.

## 1.12.0 — Tablero: ruteo que evita térmicas, conectores de peine, estética

- **El ruteo manual de un cable no puede pasar por encima de otra térmica**:
  mientras se traza, la vista previa muestra en rojo el tramo que cruzaría un
  dispositivo que no es ninguno de los dos extremos, y tanto agregar un punto
  intermedio ahí como terminar la conexión ahí se rechaza -- hay que rodear la
  térmica por el espacio libre arriba/abajo del riel (pensado para esto desde
  siempre, `BANDA`). La vista previa, además, ya se muestra en escuadra
  (horizontal/vertical) tal cual va a quedar la conexión final, no como una
  línea libre hasta el cursor.
- **El tramo final de un cable, el que cae dentro de su propia térmica de
  destino, se ve**: antes quedaba tapado por el dibujo del dispositivo (que
  se pinta encima del cableado) y sólo se notaba el puntito del pin. Ahora
  ese tramo se redibuja por encima, en el editor y en el PDF, para que se vea
  cómo el cable llega de verdad al tornillo.
- **Conector de peine**: una patita que se clipa sobre la barra de fase o de
  neutro de un peine, en el punto exacto donde se toca (no se centra solo) --
  la polaridad es automática, la de esa barra. Dos formas físicas, sólo
  visuales: superior (la pata sube) o lateral (sale en diagonal al costado).
  Es un extremo más para la herramienta de Conectar, igual que un pin o un
  caño.
- **El peine se ve como un busbar real**: la barra es mucho más gruesa, con
  un filo más claro para dar relieve metálico -- antes era una línea fina,
  difícil de distinguir de un cable cualquiera.
- **Estética sutil más realista**: degradé metálico en el riel DIN, sombra
  suave bajo cada dispositivo (para que se note que está montado, no pegado
  al fondo) y un brillito en cada tornillo -- sin cambiar la claridad del
  esquema, que sigue siendo la prioridad.

## 1.11.0 — Tablero: caños de entrada/salida independientes, ubicación por clic

- **Corrección de diseño**: la "entrada por circuito" de la 1.10.0 (el
  cablecito de colores dibujado automáticamente arriba de cada térmica)
  estaba mal pensada -- quedaba pegada a la térmica, no se podía agregar,
  quitar ni ordenar, y mezclaba el cable del circuito con el tornillo de
  la térmica como si fueran lo mismo. Se reemplaza por **caños**: nodos
  independientes, agregados a mano en una franja arriba o abajo del
  tablero (acometida, jabalina, o un circuito), que después se cablean al
  tornillo que corresponda con la misma herramienta de conexión -- igual
  que se cablearía un caño real en una obra. Mismo criterio de colores y
  grosor por sección (`seccionMm2`) que la versión anterior.
- **Bug corregido**: un protector o diferencial agregado a mano (sin
  `circuitoId`) se borraba solo la próxima vez que se sincronizaban los
  circuitos (al tocar bocas/pisos, o con "Sincronizar circuitos") --
  `sincronizar_circuitos` sólo protegía a la térmica general y a la
  bornera de tierra, no a cualquier otro dispositivo agregado aparte.
  Ahora sólo se podan las térmicas ligadas a un circuito que ya no existe.
- **Ubicación de protecciones por clic, no arrastre**: se selecciona la
  protección (en la bandeja o ya puesta en el riel) y después se hace
  clic en el riel y boca de destino -- sin drag-and-drop.

## 1.10.0 — Tablero: pines reales, DRC de polaridad, entrada por circuito, peines

- **Convención de polaridad configurable por tablero** (vivo a la izquierda
  o a la derecha de cada protección bipolar) -- un tetrapolar sigue
  teniendo el neutro fijo en el último polo, ahí no hay "izquierda o
  derecha" que elegir.
- **El nodo de conexión ahora es el tornillo real**, arriba y abajo de
  cada térmica/diferencial/bornera -- en el mismo lugar donde el símbolo
  ya los dibuja, no un punto genérico en el medio del dispositivo.
- **DRC de cortocircuito**: una conexión sólo se puede crear si los dos
  extremos son la misma polaridad (fase con fase, neutro con neutro,
  tierra con tierra). Conectar fase con neutro se rechaza al momento, con
  el motivo.
- **Entrada por circuito, importada de Circuitos**: cada térmica que
  protege un circuito (y la general, con la acometida) muestra un
  cablecito de colores arriba -- fase y neutro siempre, más tierra si el
  circuito es de los que la necesitan (TUG, TUE, ACU, OCE) -- con el
  grosor de línea proporcional a la sección real del conductor
  (`seccionMm2`). No se agrega ni se ubica a mano: aparece solo en cuanto
  la térmica está en el riel.
- **Peines**: nueva herramienta para unir en paralelo (fase con fase,
  neutro con neutro) varias térmicas contiguas de un mismo riel, en vez
  de cablear una por una.
- El PDF de conexionado dibuja lo mismo que el editor: los pines reales,
  las entradas por circuito con su grosor, y los peines.

## 1.9.1 — Tablero: ruteo manual de vuelta, y color por polaridad

Ajuste sobre la 1.9.0, después de probarla: la línea recta automática
resultaba poco práctica, y sin un color por polaridad no se podía saber
qué cable era fase, neutro o tierra con sólo mirarlo.

- **Se puede volver a rutear el cable a mano**: después de tocar el
  origen, cada clic en el lienzo agrega un punto intermedio por donde
  pasa, y el clic en el destino termina la conexión -- el extremo en
  cada dispositivo lo sigue eligiendo el sistema (arriba o abajo, según
  corresponda), pero el camino del medio lo elige el que cablea.
- **Cada conexión tiene una polaridad** (fase, neutro o tierra) elegida
  con un selector en la herramienta "Conectar", y se dibuja con el color
  correspondiente -- el mismo criterio de colores que usa el resto de la
  app (fase marrón, neutro azul, tierra verde). Se puede cambiar después
  desde el panel de detalle, sin tener que borrar y re-crear la conexión.
- El PDF de conexionado usa la ruta manual y el color real de cada
  conexión, en vez de un trazo recto único.

## 1.9.0 — Tablero: cableado simple, sin rutear nada a mano

Después de varias vueltas tratando de arreglar el ruteo manual de cables
(caños con posición exacta, peines, conectores, grilla de pines) el
problema de fondo no eran los bugs puntuales sino el modelo en sí: era
poco práctico. Se rehace el cableado desde cero, mucho más simple:

- **Una conexión ahora dice sólo "esto alimenta a esto otro"** -- se
  elige el origen y el destino (una térmica, el diferencial, la bornera,
  o la Acometida) y el sistema dibuja una línea esquemática automática.
  Ya no hay que rutear nada a mano, ni elegir por qué pin exacto entra
  cada cable.
- **Desaparecen los caños, los peines y los conectores de peine** como
  conceptos del editor -- no hacía falta ubicar una entrada de caño con
  posición y orden propios para decir que algo viene de la acometida.
  Ahora la Acometida es un único punto fijo que siempre existe, sin
  crearlo ni organizarlo.
- Dos herramientas nada más: **Mover** y **Conectar**.
- Se conservan, sin tocar, los símbolos de las protecciones (térmica,
  diferencial, protector, bornera) y el riel DIN -- lo único que cambió
  es cómo se conectan entre sí, no cómo se ven ni cómo se colocan.
- El PDF de conexionado usa el mismo modelo nuevo; la guía de tapa no
  cambió (nunca dependió del cableado).
- Compatibilidad: los tableros guardados con el sistema viejo (caños,
  peines, conectores, cables con ruta manual) abren igual que antes --
  esos datos quedan en el archivo pero el editor nuevo no los dibuja ni
  los usa. Si un tablero tenía cableado armado con el sistema anterior,
  hay que volver a conectarlo con la herramienta "Conectar" (un par de
  clics por conexión).

## 1.8.2 — Tablero: la grilla vertical, el zigzag de caños y el punto de clic

Causas reales de lo que seguía mal después de la 1.8.1:

- **La grilla vertical nunca fue realmente una grilla.** `BANDA` (78), `FRANJA_CANO`
  (58) y el cálculo del pin (`alto * 0.13`, un porcentaje) no eran múltiplos de
  la unidad de grilla -- sólo el eje X se había corregido. Ahora todas las
  medidas verticales (`BANDA`, `FRANJA_CANO`, `ALTO_DISP`, `MARGEN_PISO`, el
  inset del pin) son múltiplos fijos de la misma unidad, en los dos ejes.
- **El zigzag que alternaba la altura de los caños para que no se pisaran
  lograba lo contrario**: con la franja chica y nombres de circuito largos,
  las etiquetas se superponían o quedaban tapadas por el título de la franja.
  Se eliminó el zigzag, se agrandó la franja y las etiquetas ahora se acortan
  con "…" si no entran en el espacio fijo que les toca.
- **El clic para conectar un cable a un caño sólo se aceptaba en la puntita
  del cablecito de color, no en el ícono** (que es lo que se ve y se clickea
  naturalmente) -- por eso "no detectaba". Ahora se acepta en todo el
  trayecto, desde el ícono hasta la punta.

## 1.8.1 — Tablero: más lugar entre térmicas, cables rectos, caños arrastrables

- **Más aire entre térmicas** (la boca se agrandó para dejar un canal real a
  los dos lados de cada dispositivo) -- ese canal es por donde pasan los
  cables que van de un piso a otro o de un caño hacia un circuito, sin tapar
  el dibujo de la térmica de al lado.
- **Todo pin, caño y tramo de cable vive en la misma grilla fija.** Cualquier
  cable sale siempre derecho (un tramo recto fijo) desde el pin, la bornera,
  el caño o el peine al que se conecta, antes de poder doblar -- ya no puede
  quedar "ladeado" justo al salir de un punto de conexión.
- **Las entradas de caño se arrastran con el mouse para reordenarlas**, en
  vez de borrarlas y volver a crearlas. También dejaron de superponerse
  entre sí sea cual sea la cantidad: tienen una separación fija que alcanza
  para el ícono y la etiqueta.

## 1.8.0 — Tablero: rediseño a canvas

- **El editor de Tablero pasa de SVG/DOM a un `<canvas>` real, con cámara
  tipo Routeo** (paneo y zoom), herramientas a la izquierda con atajo de
  teclado y un cartel de ayuda fijo con el paso actual. Buscaba resolver
  las cuatro quejas del usuario sobre el entorno anterior: no se parecía a
  un tablero real, conectar cosas era confuso, no se veía qué estaba
  conectado a qué, y mover dispositivos era incómodo.
- **Los bornes de cada dispositivo (polos de térmica, terminales de
  bornera) ahora se ven siempre**, no sólo mientras la herramienta "Cable"
  está activa -- se agrandan al activarla, pero nunca desaparecen.
- **Mover una térmica es con el mouse (pointerdown/move/up), ya no con el
  drag-and-drop nativo del navegador.** Incluye arrastrar desde la bandeja
  de "sin colocar" directo a un riel.
- **Cualquier selección (térmica, cable, peine o conector) muestra su
  detalle en el panel derecho**, no sólo los dispositivos como antes --
  con botón para borrar cada uno.
- El dibujo de los dispositivos (térmica, diferencial, protector, bornera)
  sigue siendo el mismo SVG detallado de siempre; sólo cambió cómo se pinta
  (se cachea como imagen y se dibuja sobre el canvas, en vez de insertarse
  como HTML). El modelo de datos de tablero no cambió: los tableros ya
  guardados se abren igual que antes.
- Pendiente para una próxima etapa: revisar `app/pdf_tablero.py` contra el
  nuevo modelo de interacción, y el esquema unifilar editable (todavía no
  implementado).

## 1.7.0 — Nuevo módulo Red

- **Nuevo módulo "Red"** (instalación de red/datos), con tres partes:
  - **Oferta**: productos de red (router, switch, switch PoE, access point,
    cámaras, NVR, NAS, sensores, etc. -- categoría "Red y datos" agregada a
    la lista de precios) que se le ofrecen al cliente en la obra, con
    cantidad, precio congelado al agregar, nota y estado (ofrecido /
    aceptado / rechazado).
  - **Plano de red**: editor propio sobre el mismo plano y escala que
    Routeo, para ubicar dispositivos y trazar la canalización de red
    (exterior/UTP/fibra/inalámbrico) desde la entrada de servicio hasta el
    router y de ahí a cada dispositivo. Con avisos (DRC) de recorrido
    faltante, dispositivos sin conexión, tramos UTP de más de 90 m,
    presupuesto de potencia PoE excedido y cercanía con canalización
    eléctrica.
  - **Presupuesto**: los productos aceptados en la Oferta aparecen solos
    (sin duplicar datos) en una sección nueva "Instalación de red", con
    subtotal propio que suma al total, tanto en pantalla como en el PDF.
- **`obra.red`**: bloque nuevo en el contrato de `obra.json`
  (`ofertas`/`dispositivos`/`tramos`); las obras existentes sin este bloque
  lo reciben vacío al abrir, sin perder nada de lo que ya tenían.
- **Nuevo circuito "Automático de bomba"** en Routeo, con su propio elemento
  de plano "Automático de tanque" (tanque principal o cisterna, con
  Común/NC/NA) y la posibilidad de marcar un tablero como principal,
  seccional o auxiliar.
- **Fix: una caja de interruptores con más de una tecla (ej. A y B) ya no
  genera un nodo de Routeo por tecla.** Antes, al compartir la misma caja,
  la segunda tecla quedaba como un nodo duplicado y sin caño conectado
  -- ahora se fusionan en un solo nodo. Los proyectos ya guardados antes de
  este fix no se corrigen solos: hay que borrar a mano el nodo duplicado
  sobrante la próxima vez que se abra Routeo.
- **Fix: el aviso de "tramo largo, revisar caída de tensión" medía el tramo
  más largo entre cajas, no la distancia real tablero → toma/lámpara** (esa
  cuenta, que sí usa el camino completo, ya se calculaba bien en las
  Verificaciones técnicas). Se separó en un aviso propio ("tramo individual
  largo, considerá una caja de paso") para no confundirlo con la caída de
  tensión real.
- **Nuevo PDF "plano de caños"** en Routeo: un plano neutro, sin colores
  por circuito, para llevar a la obra y colocar la cañería antes de pasar
  los cables -- una hoja por cada diámetro de caño usado.
- Routeo recuerda si la última exportación de PDF fue vertical u horizontal.

## 1.6.1 — Lista de materiales: sidebar de colores, cable tipo taller/Sintenax

- **Sin la nota interna del PDF sobre confirmar cajas/térmicas contra Circuitos
  y Tablero** -- era para uso propio, no para el cliente que recibe la lista.
- **El cómputo ya no agrega solo la cantidad de cable a comprar.** Antes,
  "Actualizar cómputo" sumaba un renglón "Cable X mm² (estimado)" a la lista
  de materiales con los metros calculados; ahora esa decisión queda 100% en
  "Cable a comprar", donde el usuario pone a mano cuántos rollos necesita
  mirando el estimado. El caño sigue agregándose solo (se compra por metro,
  no hay redondeo que decidir).
- **"Cable por color" (de la 1.6.0) pasa a una columna fija a la izquierda**
  que se queda a la vista mientras se scrollea el resto de la página, en vez
  de tener que volver para arriba para consultarlo mientras se completa
  "Cable a comprar" más abajo.
- **Nuevo: cable tipo taller/Sintenax en "Cable a comprar".** Cada renglón
  tiene un selector de tipo (Unipolar / Taller-Sintenax); el tipo taller
  pide un formato (2x2.5, 3x2.5, 2x4 mm², etc.) en vez de sección + color,
  con la misma cantidad/unidad/notas que ya tenía el resto.

## 1.6.0 — Filtros de avisos, fix de teclas superpuestas, cable por color, Adicional

- **Routeo: el código de conductores del PDF ya no lleva fondo blanco** (tapaba
  el plano cuando había varios caños cerca) y la letra es más chica.
- **Routeo: "Editar etiquetas de código" ahora sólo muestra las etiquetas de
  los caños visibles** (según qué circuitos estén tildados), para poder ir
  acomodándolas de a partes en vez de todas juntas.
- **Nuevo: filtros en "Observaciones de diseño" (Routeo).** Cada tipo de
  aviso (codos de 90°, ocupación de cable, cruces a la misma altura, tramo
  largo sin caja intermedia, etc.) se puede apagar con su propio checkbox --
  útil para los que ya se resolvieron a propósito y no hace falta seguir
  viendo. La elección queda guardada en el navegador (no en la obra), y un
  tipo apagado tampoco resalta en rojo el plano.
- **Fix: cajas con más de un interruptor (varias teclas en el mismo eje)
  quedaban con las teclas de más superpuestas e imposibles de clickear** en
  Circuitos -- por eso parecían "sin asignar" para siempre por más que se
  las intentara vincular. Ahora se abren en un pequeño abanico para que cada
  tecla se pueda clickear por separado.
- **Lista de materiales: nuevo desglose "Cable por color"** dentro de Cable y
  caño (Routeo) -- antes sólo se veían los metros totales por sección,
  mezclando fase/neutro/tierra/retornos; ahora se ve cuánto de cada color
  hay en cada sección, para saber cuántos rollos de cada uno comprar.
- **Presupuesto: "Diferencia" se renombra a "Adicional"** en toda la pantalla
  y el PDF. En el PDF, el adicional ya no repite "Diferencia — Categoría"
  por cada categoría de sus ítems: ahora es un solo bloque "Adicional" con
  la lista completa sin categorizar, más simple. Nuevo selector en la
  cabecera para elegir qué PDF generar: con el adicional (como antes), sin
  el adicional, o sólo el adicional (un documento aparte para entregarlo
  solo).

## 1.5.1 — Etiquetas de código movibles y rotables, botones de PDF más cortos

- **Nuevo: "Editar etiquetas de código" en Vista.** El código de conductores
  de cada caño (de la 1.5.0, ej. `2.5(FNT)`) ahora también se puede ver en el
  editor -- tildando este checkbox aparece al lado de cada caño, se puede
  arrastrar con el mouse a donde convenga y rotar 90° con doble clic (útil
  para los tramos verticales). La posición/rotación elegida se guarda por
  caño y se usa igual en el PDF "con código de cables", así se puede acomodar
  todo antes de exportar en vez de pelear con superposiciones en el PDF.
- **Fix: los botones de PDF no entraban en una línea** y el de "Volver"
  se corría abajo cuando aparecía el aviso de guardado. Se acortaron a
  "Planos", "Código de cables" y "Materiales" (el texto completo queda en
  el título al pasar el mouse).

## 1.5.0 — PDF con código de cables, caños en paralelo separados, símbolos chicos

- **Nuevo botón "PDF con código de cables" en Routeo.** Una hoja por circuito
  elegido, igual que "PDF de planos" pero los caños se dibujan con el color
  del circuito (no el color real de cada conductor) y, al costado de cada
  caño, un código de texto con lo que lleva adentro -- p.ej. `2.5(FNT)`: un
  caño con conductores de 2,5 mm² de fase, neutro y tierra. Si el caño es
  compartido con otro circuito, el código muestra TODO lo que hay adentro
  (ej. `2.5(FNT)-4(FNT)`), aunque esa página sólo resalte un circuito -- así
  no hace falta abrir el cableado detallado para saber qué hay en un caño
  lleno. Letras: F=fase, N=neutro, T=tierra, R=retorno simple, C=combinado.
- **Fix: un caño dividido en dos caños en paralelo (ver 1.3.0) se dibujaba
  con ambos exactamente superpuestos** -- sólo se veía uno, porque comparten
  el mismo trazado de origen. Ahora se separan visualmente uno al lado del
  otro (editor y PDF), sin tocar el cálculo de cruces ni de relleno.
- **Fix: la sección del caño ya no se agranda sola.** Antes, al agregar un
  tramo a un caño compartido, si el nuevo conductor no entraba se agrandaba
  automáticamente la sección de todo el caño. Ahora un tramo nuevo sólo
  adopta la sección que el caño ya tenía (7/8" por defecto) -- si hay que
  agrandarlo, lo hace el usuario a mano desde el panel o con "Dividir en 2
  caños en paralelo".
- **Símbolos de cajas, tablero, etc. más chicos** en el plano (editor y PDF),
  para que ocupen menos lugar.

## 1.4.2 — Fix: troncal de tierra sin editar/eliminar, cable agrupado por tipo

- **Fix: no se podía eliminar ni editar un troncal de tierra ya creado.** El
  panel de "Tierra compartida" reusaba las clases `.ci-h`/`.ci-b` de las
  tarjetas de circuito, pero esas ocultan el cuerpo (`.ci-b{display:none}`)
  hasta que la tarjeta queda "activa" -- algo que nunca se activaba para un
  troncal, así que la Sección, el botón Trazar y el Eliminar quedaban
  siempre invisibles. Ahora el panel de cada troncal se muestra siempre
  completo, sin necesidad de expandirlo.
- **El cómputo de cable (Routeo y PDF) ya no separa renglones por instancia.**
  Antes cada retorno simple o combinado de iluminación tenía su propio
  renglón por luz (`RS-A`, `RS-B`, `RC-A1`...) y cada troncal de tierra su
  propio renglón con su nombre; ahora se agrupan por tipo de conductor y
  sección: todos los retornos simples de una sección suman a un mismo
  renglón "Blanco (retorno simple)", los combinados a "Amarillo (retorno
  combinado)", y toda la tierra de una sección (troncal o no) a "Verde-
  amarillo (tierra)" -- junto con "Marrón (fase)" y "Celeste (neutro)", que
  ya se agrupaban así.

## 1.4.1 — Cables ortogonales prolijos, sin totales que mezclan secciones

- **Fix: los cables dibujados en los codos del caño (vista detallada, PDF y
  editor) quedaban levemente inclinados o se cruzaban entre sí en vez de
  seguir el ángulo recto del caño.** La causa era un bug de geometría en
  `offset_poly`/`offsetPoly` (promediaba y renormalizaba las normales de los
  dos segmentos de un vértice en vez de usar la fórmula de inglete correcta),
  compartido entre `app/canaliza_geom.py` y `web/canaliza.html`. De paso se
  sacó el borde oscuro de cada conductor y se afinó el grosor de línea para
  que quede más prolijo; el tono "blanco" de retorno simple pasa a un gris
  claro para que se siga viendo sobre el fondo blanco del caño sin ese borde.
- **El cómputo de cable ya no muestra un total sumado entre secciones**
  (Routeo, PDF y Lista de materiales): son conductores de distinto color y
  función, sumarlos no tenía sentido. Se mantienen los totales por sección y
  el total de caño (que sí es homogéneo).
- **El medidor ya no aparece en la lista de cajas del cómputo de materiales**
  de Routeo (editor y PDF): lo instala la distribuidora, no es un material
  que compre la instalación.

## 1.4.0 — Routeo: tierra compartida entre circuitos, PDF sin marcas de cruce

- **PDF de Routeo: ya no se marca ningún cruce de caños.** Se había sacado la X
  roja de los cruces sin resolver en la versión anterior; ahora también se
  saca el triángulo de aviso de los cruces resueltos en altura. Esos avisos
  siguen estando en el editor (DRC y plano interactivo), sólo se sacaron del
  plano entregable.
- **Nuevo: tierra compartida entre circuitos ("troncal de tierra"), en la
  barra izquierda de Routeo.** Igual que un retorno, se traza clickeando los
  tramos por los que pasa -- pero a diferencia de un retorno no está atado a
  un solo circuito: puede pasar por tramos de tomas, especiales, exteriores o
  acometida indistintamente. Los tramos que se suman al troncal dejan de
  contar su propio conductor de tierra (ya lo lleva el troncal), que a su vez
  cuenta un solo conductor por cada caño físico que atraviesa, aunque sirva a
  varios circuitos a la vez -- así se refleja el ahorro real de cable y
  espacio en el caño de empalmar las tierras en un solo conductor. La sección
  del conductor del troncal se sugiere automáticamente como la mayor sección
  de fase entre los circuitos que lo usan (criterio conservador tipo AEA),
  editable a mano por troncal; el DRC deja explícito qué sección quedó
  asumida. Impacta también el cómputo de materiales del propio Routeo y la
  estimación de cable de la Lista de materiales (`app/materiales.py`).

## 1.3.0 — Routeo: caños en paralelo, altura de recorrido personalizada, PDF más limpio

- **Caño sobrecargado: ahora se sugiere dividir en dos caños en paralelo en
  vez de agrandar la sección.** El aviso del DRC y el botón de la propiedad
  del tramo ("Dividir en 2 caños en paralelo") reparten los tramos del caño
  compartido en dos caños físicos independientes (balanceados por cantidad
  de conductores), cada uno con la sección que le corresponda. Si el caño
  sobrecargado tiene un solo tramo (un circuito cuyos propios conductores no
  entran en ningún caño disponible), no hay nada para repartir de forma
  automática y el aviso lo indica sin mostrar el botón.
- **Nuevo recorrido "A una altura personalizada" en Routeo.** Además de "Por
  cielorraso" y "Directo entre cajas", un tramo puede ir a una altura fija
  que el usuario elige (media altura, por la losa del piso, etc.). Es una
  simplificación deliberada: a diferencia de "por cielorraso", la bajada de
  cada caja no se reparte entre tramos de una misma cadena.
- **El PDF de Routeo ya no marca con una X roja los cruces de caños sin
  resolver en altura.** Esa marca sigue estando en el editor (junto con el
  aviso del DRC); en el plano entregable se sacó para no ensuciarlo. Los
  cruces resueltos en altura siguen marcados con el triángulo de aviso.

## 1.2.0 — La app se cierra sola al cerrar el navegador, sin ventana de consola

- **La ventana negra de consola ya no se ve.** Antes era la única forma de
  cerrar la app (cerrándola, o con Ctrl+C), así que se dejaba a propósito.
  Ahora cada página manda un "latido" al servidor cada 5 segundos
  (`web/latido.js`, mismo patrón que ya usaba `lock.js` para el bloqueo de
  edición, pero en las 11 páginas, no sólo las que editan una obra). Si
  deja de llegar cualquier latido por 40 segundos -- es decir, cerraste el
  navegador -- el servidor se cierra solo. Con esa forma de salir ya
  garantizada, la consola se oculta del todo en vez de dejarla de fondo.

## 1.1.0 — Estado de módulos semi-automático, pantalla de obra rediseñada

- **Nuevo: estado de cada módulo (Circuitos, Tablero, Routeo, Presupuesto,
  Lista de materiales, Verificaciones técnicas), semi-automático.**
  Reemplaza al checklist manual viejo (4 módulos, sin quién/cuándo).
  `contrato.estado_modulos()` sugiere un valor a partir de datos reales de
  la obra (hay circuitos sin errores de validación, una térmica realmente
  asignada a un circuito, al menos un tramo trazado, el presupuesto
  congelado, etc.), pero cualquier click manual sobre el LED de un módulo
  lo pisa y queda registrado con quién y cuándo
  (`GET/POST /api/obras/<id>/modulos`). Si después los datos reales dejan
  de respaldar una decisión manual (por ejemplo, se borra el único
  tablero después de marcarlo terminado a mano), el LED lo avisa con un
  anillo ámbar en vez de mentir en verde -- no se revierte solo. El
  checklist viejo se conserva en el contrato y se usa como semilla para
  no perder decisiones ya tomadas.
- **Pantalla de obra rediseñada**, en tres columnas: a la izquierda,
  Resumen (ahora en filas compactas, no tarjetas) e Informe general justo
  debajo; en el medio, Plano, Módulos (ahora una grilla de tarjetas con
  ícono y LED en vez de una lista con checkbox) e Historial; a la
  derecha, los datos fijos del proyecto y Seguimiento. Historial ahora
  tiene filtros por usuario/módulo/texto, por rango de fecha y por
  orden, además de mostrar sólo lo último por defecto (antes mostraba
  las 15 entradas más recientes siempre). "Borrar", "Descargar obra.json"
  y "Subir al repositorio" se movieron a la barra superior.
- **Home**: "Actividad reciente" pasó a su propio panel a la derecha, en
  vez de apilado debajo de Ganancias a la izquierda.

## 1.0.1 — La sincronización ahora sí trae el plano PDF

- **Fix**: sincronizar una obra subía el plano al repositorio pero nunca lo
  bajaba -- `sync.py` sólo manejaba `obra.json`/`resumen.json`. Ahora
  `subir_obra()`/`traer_obra()` también suben/bajan el PDF, comparando por
  el hash sha256 que ya se guardaba en `plano.hash` para no repetir la
  transferencia si no cambió.
- **Fix**: una obra que ya estaba bajada a un equipo *antes* de este
  arreglo nunca volvía a pasar por el código que trae el plano, por más
  veces que se sincronizara (abrir una obra ya presente localmente no
  pasa por `traer_obra()`). Nueva `sync.asegurar_plano()`, enganchada en
  la lectura normal de la obra, completa el PDF que falte sin tocar el
  resto de `obra.json` -- no arriesga pisar cambios locales sin subir.
- **Fix**: la URL de la API de GitHub se armaba sin codificar la ruta, así
  que un nombre de plano con espacios (algo común: "PLANOS SARMIENTO-
  PLANTA ELECTRICIDAD.pdf") rompía el pedido HTTP antes de llegar a
  GitHub. Ese error en particular no quedaba atrapado, y el hilo del
  pedido moría sin responder nada -- en el navegador se veía como
  "NetworkError when attempting to fetch resource", sin ninguna pista.
  Ahora la ruta se codifica bien, `_pedir()` atrapa también timeouts
  crudos de lectura, y el servidor tiene una red de contención general
  para que cualquier error inesperado devuelva un mensaje legible en vez
  de cortar la conexión en seco.

## 1.0.0 — Primera versión estable: el ciclo completo funciona de punta a punta

Plano → extracción → revisión → circuitos → routeo → tablero → materiales →
presupuesto → seguimiento de pago, con una obra real, sin pasos rotos. A
partir de acá rige semver como corresponde (ver `VERSIONING.md`): `MAJOR`
para cambios que rompen el contrato de `obra.json`, `MINOR` para
funcionalidad nueva compatible, `PATCH` para arreglos.

- **Routeo: nuevo aviso de DRC de caída de tensión real por circuito**,
  usando la misma tabla de ampacidad y los mismos límites (3% iluminación,
  5% el resto) que ya usaba Verificaciones técnicas -- expuestos una vez
  al abrir el módulo (`caida_tension.config_publica()`), sin duplicar la
  lógica en el cliente ni pegarle al servidor en cada recálculo. Calcula
  la distancia real tablero → punto más lejano de cada circuito (Dijkstra
  sobre sus propios tramos, igual que hace Verificaciones técnicas del
  lado del servidor) y avisa con el % calculado, el límite, y la próxima
  sección normalizada que lo resuelve.
- **Routeo: nuevo aviso configurable de "tramo sin caja intermedia"**
  (5 m por defecto, editable en Reglas de diseño), independiente del
  aviso de tramo largo existente -- sugiere agregar una caja de paso para
  facilitar el tendido del cable.
- **Routeo: reorganización de avisos del DRC.** El botón "Configurar
  reglas y capacidades" se movió a la barra superior (antes había que
  scrollear el panel derecho hasta el final). La lista de avisos, antes
  siempre expandida y mezclada con la selección activa y el cómputo de
  materiales, ahora es un resumen compacto + botón "Ver detalle" que abre
  un modal con todos los avisos agrupados por tipo (Caños y capacidad,
  Tramos y tendido, Cruces de caños, Caída de tensión, Cajas, Circuitos y
  tablero, Calibración) y ordenados con los errores siempre primero. Un
  contador chico junto a los controles de zoom (✕ errores, ⚠ avisos,
  oculto si no hay nada) da acceso rápido al mismo modal sin tener que
  mirar el panel lateral.
- **README actualizado** para reflejar qué módulos están realmente hechos
  (Validador, Canalización y Cómputo ya lo estaban, el README no lo
  decía) y se vació el backlog de un ítem que ya se había resuelto
  (informe general consolidado).

## 0.36.0 — Routeo con PDF de servidor, historial y bloqueo entre usuarios, dashboard de ganancias, tema oscuro, y checkpoints de presupuesto

- **Routeo: el PDF ahora se genera del lado del servidor**, igual que el
  resto de los módulos, en vez de armarse con jsPDF en el navegador
  (`app/canaliza_geom.py`, puerto a Python de la geometría que antes sólo
  vivía en `canaliza.html`; `app/pdf_routeo.py`, con el mismo sistema
  visual que presupuesto/materiales). El botón "Exportar PDF" se dividió
  en dos: uno para los planos y otro para el resumen de materiales, con
  una vista previa más grande. Los tramos y cajas con error de DRC se
  siguen marcando en rojo en el plano. De paso se corrigieron varios bugs
  reales encontrados al portar y probar esto: el recorrido vertical "por
  cielorraso" contaba el desnivel dos veces en cadenas de cajas al mismo
  nivel (corregido en `canaliza_geom` y `materiales.py` por igual); las
  líneas de color de los conductores se transformaban dos veces y
  colapsaban cerca del origen de la página; el tamaño del overlay
  dependía del recorte del plano en vez del área de la hoja, quedando
  desproporcionado en planos apaisados; el zoom se asumía siempre 3.0 en
  vez de derivarlo de la obra (afectaba obras viejas con `ZOOM_PLANO=2`);
  y las etiquetas de nodo por punto tapaban el dibujo, así que se
  sacaron (el circuito ya está en el título de la hoja y en la tabla de
  tramos). También se corrigió que el modal de vista previa quedara
  angosto por el `max-width` del modal base.
- **Barra superior unificada entre módulos**: "Volver" pasa a texto plano
  al final de la barra en todos lados, "Guardar" (cuando existe) queda
  inmediatamente a su izquierda con el mismo estilo ámbar, y Routeo/
  Circuitos/Tablero quedan con la misma disposición de acciones.
- **Presupuesto: panel de "Cómputo automático"**, siempre visible, que
  muestra lo que detectó el plano (puntos simples/combinados, artefactos,
  tomas comunes y especiales) independiente de ediciones manuales a la
  cantidad de cada renglón. El informe general suma un módulo de "Lista
  de materiales" (con opción de imprimir con o sin precio), y las filas
  de módulo en la pantalla de obra pasan a ser tarjetas clickeables
  enteras en vez de bloque de texto + botón "Abrir".
- **Sincronización: borrar una obra ahora puede borrarla también del
  repositorio de GitHub**, no sólo en este equipo (`github.borrar_archivo/
  borrar_carpeta`, `sync.borrar_obra_remota`). El borrado local siempre
  se hace primero; si falla el borrado remoto no bloquea salir de la
  pantalla, sólo avisa.
- **Historial de actividad y bloqueo blando entre usuarios ("semáforo").**
  Guardados deliberados (Guardar explícito, extracción, sincronizar
  circuitos, crear tablero, cambios de seguimiento) quedan anotados en
  `obra.historial` (quién, qué módulo, qué resumen; tope 200 entradas) y
  viajan con el resto de `obra.json`. La pantalla de obra muestra las
  últimas 15; un botón "Historial" en el home junta el historial completo
  de todas las obras (`GET /api/historial`), filtrable por obra/usuario/
  módulo. Como no hay servidor central -- cada usuario corre la app en su
  propia máquina y sólo coordinan a través del repositorio de GitHub --
  el bloqueo es blando: abrir un módulo de edición toma un `lock.json` en
  la carpeta de la obra en el repo, y otro usuario ve un overlay con quién
  lo tiene y desde cuándo, con opción de "Forzar apertura"; expira solo a
  los 20 minutos sin señal de vida, y falla abierto ante cualquier error
  de red o de GitHub (el chequeo de conflicto por SHA al subir sigue
  siendo el respaldo real).
- **Dashboard de estadísticas en el home**: cantidad de obras por estado,
  obras con pago pendiente, total presupuestado, y un feed de actividad
  reciente entre todas las obras -- todo calculado en el cliente a partir
  de los datos que ya se traían para la grilla. Resumen/Ganancias/
  Actividad reciente se mudaron a una barra lateral fija, dejando la
  lista filtrable de obras como contenido principal.
- **Ganancias**: `presupuesto.eventos_ganancia()` reconoce el ingreso a
  medida que se cobra de verdad (recorriendo los cambios de "pago" en el
  historial de seguimiento), no todo de una vez al marcar "pagado" -- así
  un trabajo cobrado en cuotas cuenta bien por cuota. El home muestra este
  mes, este año, y promedio por obra (sólo obras totalmente pagadas,
  corregido después de notar que promediaba también parciales y
  aprobadas sin cobrar) más un gráfico de barras de los últimos 7 meses.
  Los pagos parciales ahora se pueden cargar como monto directo además de
  porcentaje, congelando un "montoDelta" exacto en cada evento del
  historial para que el reconocimiento de ingreso no dependa de estimarlo
  después.
  - **Fix crítico**: `contrato.total_presupuesto()` leía `item["precio"]`
    en vez de `"precioUnitario"`, así que el total de cada tarjeta de obra
    venía mostrando "—" desde que existe el campo. También sumaba mal
    porque no incluía `extras` ni `diferencia`.
  - **Fix crítico**: después de revertir un pago, la ganancia mostrada no
    volvía a $0. Dos causas compuestas: el cálculo de "ya cobrado" sólo
    sumaba entradas con `montoDelta` explícito, ignorando entradas viejas
    del historial anteriores a ese campo; y datos reales ya guardados en
    este equipo tenían esa inconsistencia congelada en el historial.
    Se unificó el cálculo en una sola función (`monto_evento_pago`) usada
    en los dos lugares, y `eventos_ganancia()` ahora reconcilia: la suma
    de eventos de una obra siempre coincide con su `pago.porcentaje`
    actual, absorbiendo cualquier desvío en el evento más reciente.
    Verificado contra las dos obras reales de este equipo que lo sufrían.
- **Tema oscuro en toda la app.** Cada módulo ya dibujaba su interfaz a
  partir de variables CSS propias, así que fue sobre todo un cambio de
  paleta en cada `:root` -- grises y azules apagados, sin selectores
  nuevos para la mayor parte. Quedan intencionalmente claras las
  superficies que muestran el plano fotografiado con su propio fondo
  blanco (canvas de Circuitos/Revisor/Routeo, miniaturas del selector de
  página del PDF) y la maqueta de gabinete/riel de Tablero, que representa
  un tablero físico de color claro. Corregidos varios puntos con color
  claro fijo por fuera de las variables (fondos de tabla/select, franja
  de fila "opcional" y cartel de error en Presupuesto, flechas de orden
  sin clase en Precios/Materiales cayendo al estilo nativo de botón), el
  texto negro en las tarjetas de obra del home (Chromium usa el color de
  botón claro por defecto si la página no declara `color-scheme: dark`,
  sin importar la paleta propia), y el gráfico de Tablero quedaba pegado
  a la izquierda en vez de centrado. Ajustes menores después: se sacaron
  las flechas nativas de incrementar/decrementar en los campos numéricos
  (impracticables, a pedido), se sacó la columna de reordenar en Precios
  (el orden se maneja a mano), los campos de cantidad/precio unitario de
  Presupuesto pasaron a tener borde visible, y el fondo del canvas de
  Routeo se oscureció (la hoja del plano se mantiene blanca).
- **Presupuesto: checklist de módulos, checkpoints y sección Diferencia.**
  Un checkbox "Terminado" en Tablero/Routeo/Presupuesto/Lista de
  materiales, independiente de los indicadores automáticos de progreso --
  es una marca manual de que esa etapa está realmente cerrada. Un botón
  "Guardar checkpoint de hoy" congela `{fecha, quién, total}` en
  `obra.checkpoints`, como referencia fechada de cuánto valía el trabajo
  en ese momento. "Diferencia" es una tercera sección de ítems en
  Presupuesto, con la misma estructura que Trabajos/Extras (tabla propia,
  agregar de la lista de precios o personalizado, opcional) pero separada
  y marcada como su propio bloque en el PDF -- para lo que el cliente
  pide agregar después de un checkpoint, mostrando claro qué era el
  alcance original y qué se cobró aparte. `total_presupuesto()` y
  `presupuesto.totales()` ya suman Diferencia al total general.
- **Estadísticas del home ajustadas**: "Total presupuestado" ahora sólo
  cuenta obras aprobadas, en curso o realizadas (no preliminares), y se
  agregó "Pendiente de cobrar" sobre esas mismas obras, descontando lo ya
  cobrado en pagos parciales.
- **La vista previa del PDF de Presupuesto se movió adentro del propio
  módulo** (antes sólo estaba en la tarjeta de la obra), para no tener
  que salir a revisar el resultado.
- **Informe general: Tablero ahora imprime sólo la guía de tapa** (cómo
  va a quedar), sin la hoja de conexionado -- ese es detalle de
  instalación, no algo para mostrarle al cliente (`pdf_tablero.
  generar_tapa()`; la descarga individual del PDF de Tablero sigue
  trayendo las dos hojas). El esquema unifilar no se va a implementar por
  ahora: su botón queda oculto en Tablero y su casillero desaparece del
  checklist del informe general, pero el código de fondo
  (`generar_unifilar`, la ruta, el manejo en `pdf_informe.py`) sigue
  intacto.

## 0.35.1 — Caída de tensión: capar "I máx" a la ampacidad real del conductor

- **Fix**: "I máx" despejaba la corriente que produce el ΔV % límite pero no la
  comparaba con la ampacidad del conductor, dando valores físicamente
  imposibles en tramos cortos con sección generosa (ej. 246 A en 6 mm²). Ahora
  `I_máx = min(I por caída, ampacidad del conductor)`.
- **Nuevo campo `factor_limitante`** por tramo: "caída de tensión" o "ampacidad
  del conductor" -- deja claro cuál de los dos criterios mandó en el resultado.
  Cuando manda la ampacidad, el estado OK aclara que el tramo es corto para que
  la caída sea la restricción.
- **"Largo máx"**: por encima de un tope de referencia (500 m, configurable con
  `largo_ref_m`) se informa como no limitante en vez de mostrar un número sin
  utilidad práctica.
- Aplica a todos los circuitos terminales y a la acometida; el conductor de PE
  no lleva este cálculo.

## 0.35.0 — Caída de tensión: lógica propia por tipo de conductor

- **El análisis distingue tres tipos de conductor**, identificados por el tipo
  del circuito (ACO / PAT / resto):
  - **Circuitos terminales**: sin cambios respecto de 0.34.0.
  - **Acometida / alimentador principal**: el peor caso usa
    `min(ampacidad del conductor, corriente del interruptor general del
    tablero)` -- la corriente del general se toma del módulo de Tablero, no
    como protección propia del tramo. Si todavía no hay interruptor general
    definido, se calcula con la ampacidad y el estado queda "Falta
    interruptor general" (pendiente de confirmar).
  - **Conductor de protección / PAT**: se excluye del cálculo de caída de
    tensión. En su lugar se verifica la relación de sección PE/fase
    (IEC/IRAM 60364-5-54: S_PE = S_fase hasta 16 mm², 16 mm² entre 16 y 35,
    S_fase/2 por encima) y, si se dispone del dato, la resistencia de puesta
    a tierra contra su límite (TT: U_L / IΔn; TN / IT quedan fuera de esta
    versión). Estado "Cumple PE/fase" / "No cumple".
- `caida_tension.py`: nuevas funciones `tipo_conductor_de`, `seccion_pe_minima`,
  `limite_resistencia_pat`; `analizar_tramo` pasa a ser un despachador.
- Verificaciones técnicas muestra cada conductor con las columnas y el estado
  que le corresponden.

## 0.34.0 — Cálculo de caída de tensión en Verificaciones técnicas

- **Nuevo módulo de cálculo `app/caida_tension.py`** (puro, sin I/O): dado
  largo, sección, material, sistema mono/tri y corriente, calcula ΔV y ΔV %.
  También el inverso (corriente máxima para un ΔV % límite) y el largo máximo
  admisible. Tabla de ampacidad y ρ según IRAM (método B1, 2 conductores en
  caño, PVC), con la estructura lista para NEC / IEC y para factores de
  corrección (temperatura, agrupamiento) más adelante.
- **Verificaciones técnicas ahora muestra, por circuito:** ΔV % en el peor
  caso (corriente = ampacidad del conductor), corriente máxima admisible por
  caída, largo máximo admisible, estado (OK / excede longitud / excede
  caída) y, si excede, la próxima sección normalizada que lo resolvería.
  Límites por defecto: 3 % iluminación, 5 % el resto. Sistema monofásico
  230 V salvo que el circuito tenga una seccional de 3+ polos.
- Pendiente: llevar esta verificación también al DRC de Routeo, para ver la
  alerta mientras se diseña el tendido.

## 0.33.0 — Verificaciones técnicas como módulo propio, jabalina configurable, y avisos de Routeo clickeables

- **"Verificaciones técnicas" pasa a ser un módulo aparte**, al que se entra
  desde la ventana de la obra igual que a Circuitos, Tablero o Routeo
  (`web/verificaciones.html`, endpoint `GET /api/obras/{id}/verificaciones`).
  Se sacó la sección que estaba dentro de la Lista de materiales.
- **Routeo: los avisos y errores del DRC ahora son clickeables.** Al tocar
  la fila de un aviso ("tal caño colapsado", "tramo sin cerrar", etc.) la
  vista se centra en el tramo o la caja señalada, queda seleccionada, y se
  resalta un segundo con un pulso para ubicarla rápido.
- **Routeo: la jabalina de puesta a tierra se configura al agregarla al
  plano.** En su panel se elige la sección (1/2" / 5/8" / 3/4") y el largo
  en metros; por defecto es 3/4" x 1,5 m. Ese dato se impacta en la Lista
  de materiales (antes estaba fijo en 5/8" x 2,40 m).
- **Lista de materiales: el color "Azul (neutro)" pasa a "Celeste
  (neutro)"**, unificado con la nomenclatura de Routeo y Tablero. Los
  cables ya cargados se migran solos.

## 0.32.0 — Lista de materiales: cómputo inicial automático, cable por rollo o metro, y apartado de Verificaciones técnicas

- **Interruptor general, diferencial y protector de tensión en el cómputo.**
  Se agrupan por especificación entre todos los tableros de la obra ("Interruptor
  diferencial 40 A 30 mA monofásica", etc.) y se muestran junto a las térmicas
  en la pantalla de materiales.
- **PDF de materiales: columna de link de compra.** Si un ítem del catálogo
  tiene link, el renglón del PDF queda clickeable y muestra el dominio.
- **Los metros de cable y caño estimados de Routeo ya no salen en el PDF.**
  Se siguen viendo en pantalla para control, pero en la lista que se entrega
  el cable va por la sección "Cable a comprar" (que el usuario redondea).
- **El cómputo se corre solo la primera vez que se abre el módulo** de una
  obra; después se actualiza a mano con el botón de siempre. La obra queda
  marcada para no repetirlo.
- **Sección "Cable a comprar" con unidad elegible:** por rollos o por metros,
  con cantidad editable. Va tal cual al PDF.
- **Nuevo apartado "Verificaciones técnicas":** por circuito, la distancia
  más larga desde el tablero hasta su punto más alejado siguiendo la
  canalización de Routeo (tramo horizontal + bajadas), con la sección y la
  protección del circuito. Es la base para estimar caída de tensión y fijar
  límites de consumo; el cálculo de la caída todavía no se hace acá.

## 0.31.0 — avisos de Circuitos clickeables, y Lista de materiales completa: catálogo con precio/link/orden, cómputo real de Routeo/Tablero, y PDF propio

- **Circuitos: los avisos del DRC ahora se pueden clickear.** "Quedan 2 sin
  circuito", "TUG1 tiene un elemento que no es de su tipo", etc. -- al
  clickearlos, resalta el/los elementos en el plano (con scroll automático
  y un pulso animado) o, si la obra no tiene plano, en la lista. Los avisos
  de un circuito completo (circuito vacío, sección insuficiente...)
  seleccionan y hacen scroll hasta la tarjeta de ese circuito.
- **Lista de materiales: catálogo con precio estimado, link de referencia y
  orden propio.** Nueva pantalla en el home ("Materiales típicos"), con el
  mismo formato de la lista de precios: categorías, buscador, reordenar con
  flechas, y ahora también un link de referencia (con botón "abrir ↗") y un
  precio estimado editable en lote por porcentaje.
- **El cómputo automático por obra ahora es mucho más completo:**
  - Las cajas (octogonales, rectangulares, de inspección) salen de lo que
    ya se extrajo o se agregó a mano en Routeo (`canalizacion.nodes`, la
    fuente más exacta) en vez de aproximarse sólo con Circuitos; si
    todavía no se ruteó nada, cae a la aproximación anterior con una nota
    aclarando que es eso, una aproximación.
  - Térmicas y protecciones agrupadas por corriente y fases ("Térmica C10
    monofásica x2", etc.) de todos los tableros de la obra juntos.
  - Tableros con sus bocas y "niveles" (se usa esa palabra en vez de
    "piso", como se pidió).
  - Jabalina de PAT + su caja de inspección, con sección y largo estándar
    (5/8" x 2,40 m).
  - Metros estimados de cable (por sección) y de caño (por diámetro),
    calculados con la misma lógica que usa Routeo para largo horizontal +
    bajadas y agrupamiento de caños compartidos (contados una sola vez,
    no una vez por cable) -- verificado a mano con un caso de prueba, las
    cuentas coinciden exactamente. Es una estimación: para el cómputo
    detallado, se sigue usando la propia exportación de Routeo.
  - Todo esto se auto-matchea contra el catálogo por nombre exacto, y si
    no existe se crea ahí mismo -- así, obra tras obra, se usan siempre
    los mismos ítems en vez de ir acumulando variantes parecidas. Botón
    "Actualizar cómputo" en la pantalla de la obra para dispararlo cuando
    haga falta, sin pisar lo que se haya agregado a mano.
- **PDF propio para la lista de materiales** (`app/pdf_materiales.py`),
  con el mismo estilo visual que el presupuesto (marca de agua, logo,
  tablas por categoría, reusando esas piezas directamente en vez de
  duplicarlas) y un checkbox para incluir o no el precio estimado -- para
  cuando sólo se entrega la lista de qué comprar, sin decir cuánto sale.
- Probado de punta a punta con Puppeteer contra un servidor real: cómputo
  automático correcto con datos de Tablero y Routeo reales, el catálogo
  suma los ítems nuevos creados automáticamente (de 12 a 24 en la prueba),
  la vista previa del PDF se abre sin errores, y una batería de regresión
  de 8 verificaciones (precios, catálogo, DRC, materiales, presupuesto,
  informe general, tablero, PDF de materiales) pasa completa.

## 0.30.0 — el PDF de Routeo pesa muchísimo menos, el informe general ya incluye su plano de verdad, y nuevo módulo de Lista de materiales

- **Bug real corregido: el PDF de Routeo (no sólo el informe general)
  pesaba muchísimo más de lo que debería.** Investigando por qué el
  informe general no podía sumar el plano de Routeo ("demasiado pesado"),
  aparecieron dos causas reales:
  - `addImage()` de jsPDF no llevaba parámetro de compresión al embeber
    las hojas en PNG. Sin eso, jsPDF guarda la imagen como bitmap crudo
    sin comprimir, en vez de aprovechar que un PNG ya viene comprimido.
    Medido en una hoja de prueba: pasó de pesar más de 100 MB a pesar
    160 KB con el fix -- una hoja de ~700 KB de PNG se estaba infliendo a
    más de 100 MB en el PDF final. Se agregó compresión sin pérdida (no
    cambia el color ni la nitidez) a `putPlan()`. Esto mejora **cualquier**
    PDF que se exporte desde Routeo de acá en más, no sólo el informe.
  - Un bug clásico de JavaScript con iframes: el PDF que arma Routeo
    adentro del iframe oculto (para el informe general) queda en otro
    "realm" de JavaScript -- aunque es un `ArrayBuffer` perfectamente
    válido, la librería que une los PDFs no lo reconocía como tal. Se
    corrige copiándolo al contexto de la página principal antes de
    usarlo.
  - Además, el informe general ahora arma sólo la hoja general de Routeo
    (todos los circuitos juntos), no el PDF completo con una hoja por
    circuito -- de raíz, no como parche: no tiene sentido cargar el detalle
    circuito por circuito en un informe general, y eso también ayuda con
    el peso. El detalle completo se sigue exportando aparte, desde el
    propio botón de Routeo.
  - Probado de punta a punta con Puppeteer contra un servidor real, con
    un plano y un tramo de prueba cargados a propósito: el informe general
    ahora sí incluye la hoja de Routeo real (con el plano de fondo, el
    cableado y las referencias), en un PDF combinado de ~166 KB.
- **Nuevo módulo: Lista de materiales.** Cómputo automático de cajas
  (octogonales, rectangulares, de inspección) y de cada tablero con sus
  accesorios y PAT, sin tipear nada nuevo -- sale de lo que ya está
  cargado en Circuitos y Tablero. Sigue funcionando en obras preliminares,
  antes de rutear nada (las cajas de inspección, que dependen de Routeo,
  simplemente dan 0 con una nota, en vez de fallar).
  - Catálogo de productos reutilizable entre obras (`app/materiales.py`,
    mismo patrón que la lista de precios): peines, conectores, borneras de
    tierra, soportes para caños externos y corrugados, tornillería, con
    una semilla inicial y la posibilidad de agregar más ítems propios
    desde la pantalla.
  - Por cada obra, elegís cuántos de cada producto del catálogo hacen
    falta, y podés marcar qué rollos de cable (sección + color) conviene
    comprar.
  - Pantalla nueva `materiales.html`, con su lugar en el menú de la obra.
    Probado con Puppeteer: cómputo correcto, agregar producto y rollo de
    cable, persistencia confirmada releyendo la obra de disco, y la
    navegación de ida y vuelta funcionando.
- Corrida una batería de regresión completa (10 verificaciones: precios,
  materiales, circuitos, presupuesto, tablero, unifilar, informe general,
  seguimiento de pago, Routeo sin errores de consola, navegación de los 5
  módulos) contra un servidor real desde el paquete final -- todo pasa.

## 0.29.0 — preinstalación de AA ya no choca con TUE, Trabajos vs Extras depende de la categoría, e informe general con el plano real de Routeo

- **Bug real corregido: una preinstalación de aire acondicionado en un
  circuito TUE se marcaba como error de compatibilidad.** La preinstalación
  de AA tenía su propia familia (`tomas_aa`, para poder tener también un
  circuito ACU dedicado) separada de "tomas especiales" (`tomas_especial`,
  para TUE), y esas dos familias no se aceptaban entre sí. Ahora un TUE
  también acepta preinstalaciones de AA -- ACU sigue existiendo aparte
  para cuando de verdad se quiere un circuito exclusivo para eso. Corregido
  en el backend (`vinculos.py`) y en su espejo del lado del cliente
  (`circuitos.html`). Probado con el caso exacto reportado: ya no aparece
  ningún aviso.
- **Presupuesto: Trabajos vs Extras ahora depende de la categoría del
  ítem, no de si se agregó a mano.** El código ya tenía un concepto de
  categorías "aparte" del trabajo troncal (`Trabajos adicionales`,
  `Automatizaciones`), pero no se usaba al agregar un ítem manual desde la
  lista de precios: todo cualquier cosa (incluido un tablero) caía siempre
  en "Extras". Ahora:
  - Tableros, PAT, y cualquier categoría que no sea "aparte" caen en
    "Trabajos" -- son trabajo de la instalación, aunque no se cuenten
    solos desde el plano.
  - Automatismos y conexión al medidor (las categorías sí marcadas como
    "aparte") siguen cayendo en "Extras".
  - Se agregó un botón (⇄) en cada fila para mover cualquier ítem entre
    las dos tablas a mano, para cuando la clasificación automática no sea
    la que corresponde en un caso puntual.
  - Se corrigió de paso que "Recalcular del plano" borraba cualquier ítem
    de Trabajos agregado a mano en el próximo recálculo (ya pasaba antes
    con los ítems que sí venían del plano; ahora los agregados a mano se
    conservan, igual que ya se hacía con Extras).
  - Probado con Puppeteer contra un servidor real: agregar "Tablero
    principal monofásico" (categoría Tableros) cae en Trabajos; agregar
    "Flotante a 220V" (categoría Automatizaciones) cae en Extras; el botón
    de mover funciona en los dos sentidos; y un ítem de Trabajos agregado
    a mano sobrevive a un recálculo, confirmado releyendo el archivo en
    disco.
- **Informe general: ahora puede incluir el plano real de Routeo, no sólo
  un resumen de materiales.** El plano de Routeo se dibuja en el navegador
  con la foto del plano como fondo -- no se puede generar del lado del
  servidor sin reimplementar ese dibujo. En vez de eso, el informe ahora
  reutiliza el propio generador de PDF de Routeo: un iframe oculto carga
  ese módulo, genera su PDF real (el mismo que ya arma el botón "Exportar
  PDF" de Routeo), y el resultado se une en el navegador con el resto del
  informe. "Routeo -- plano completo" y "Routeo -- resumen de materiales"
  quedan como dos opciones separadas (esta última, sin marcar por
  defecto, porque según indicaron todavía se está ajustando).
  - `canaliza.html`: nuevo hook `window.canalizaGenerarPdfBytes()` que
    arma la misma lista de hojas que el diálogo "Exportar PDF" (todo
    tildado) y devuelve los bytes en vez de mostrar la vista previa.
  - Bug real encontrado al probar esto de punta a punta: había una
    condición de carrera en la integración con la obra -- `canalizaListo`
    se marcaba en `true` al terminar el arranque propio de Routeo, pero la
    carga del plano y los circuitos de la obra pasa después, de forma
    asincrónica, en un listener aparte. Se agregó un flag nuevo
    (`canalizaObraCargada`) que se marca recién cuando esa carga termina
    de verdad, y el informe general espera ese flag en vez del anterior.
  - Probado con Puppeteer contra un servidor real, con un plano y un
    tramo de routeo de prueba cargados a propósito: confirmé que el hook
    devuelve un PDF válido en aislado, y que la orquestación completa
    (buscar el informe del servidor + generar el de Routeo + unirlos)
    llega hasta el paso final de unión. Con un plano de prueba muy grande
    encontré que la librería de unión de PDFs puede fallar al cargar un
    archivo demasiado pesado -- se agregó un mensaje de error claro para
    ese caso ("puede ser demasiado pesado, exportalo aparte") en vez de
    dejar pasar un error críptico de la librería.

## 0.28.0 — la app pasa a llamarse FY Manager, marca de agua visible de verdad, informe general, seguimiento de pago, circuitos más flexibles y PDF combinado de tableros

- **La app pasa a llamarse FY Manager.** Cambiado en todos lados: título y
  encabezado, mensajes de consola, PDFs, README, y el nombre del `.exe`. La
  migración automática de carpeta de datos ahora reconoce la cadena
  completa de nombres viejos (`ObrasElectricas` → `FY-App` → `FY Manager`),
  así que si había obras guardadas con cualquiera de los nombres
  anteriores, se mudan solas la primera vez que se abre la app -- no se
  pierde nada.
- **La marca de agua del presupuesto casi no se veía -- bug real
  encontrado: no era la opacidad, eran las tablas.** Los fondos de fila del
  presupuesto (encabezado navy y filas cebra) eran 100% opacos y tapaban
  la marca por completo apenas había una tabla encima (que es casi toda la
  hoja). Confirmado con una prueba aislada de que `fill_opacity` funciona
  en esta versión de PyMuPDF, se les bajó la opacidad a los fondos de fila
  (82%) para que la marca se vea a través, y se subió también el nivel
  base de la marca (12%→22%), que incluso translúcida se notaba muy débil.
  Probado generando un presupuesto real con una marca de agua de prueba:
  ahora se lee con claridad detrás de las tablas.
- **El esquema unifilar (beta) ya no viaja pegado al PDF de Tablero.**
  Ahora tiene su propio botón ("Unifilar (beta)") y su propia ruta
  (`/tableros/{id}/unifilar.pdf`). El PDF principal de Tablero volvió a
  ser sólo conexionado + guía de tapa.
- **Informe general de la obra**, nuevo (`app/pdf_informe.py`): un solo PDF
  armado a partir de las páginas que ya arma cada módulo (siguiendo el
  diseño que ya estaba anotado en el backlog del README), con portada y
  checkboxes para elegir qué incluir -- Circuitos, Tablero(s), Routeo
  (resumen de materiales, no el plano visual: ese se sigue exportando
  desde el propio módulo), Presupuesto, y el esquema unifilar (beta, no
  viene marcado por defecto). Se accede desde la pantalla de la obra.
- **PDF combinado de todos los tableros**, nuevo: cuando una obra tiene
  tablero principal y seccionales, "Descargar todos (PDF)" en la pantalla
  de la obra los junta uno a continuación del otro en un solo archivo
  (aparece sólo si hay 2 o más tableros).
- **Seguimiento de estado y pago**, nuevo: el esquema de datos ya tenía
  desde el principio un lugar para esto (`seguimiento.pago.estado` y
  `porcentaje`), pero nada lo llenaba todavía. Ahora hay un panel en la
  pantalla de la obra para cambiar el estado de la obra y el estado de
  pago (pendiente / parcial con % / pagado), con un historial de quién y
  cuándo cambió cada cosa. De paso se corrigió un bug real: el subtítulo
  de la pantalla de la obra leía el estado de un campo que no existía
  (`obra.obra.estado` en vez de `obra.seguimiento.estado`), así que nunca
  mostraba nada ahí.
- **Circuitos: agregar una toma con nombre (heladera, microondas,
  termotanque, cocina) a un circuito general ya no se bloquea.** Antes,
  clickear una toma especial para agregarla a un circuito que no fuera de
  su misma familia tiraba un mensaje ("no entra en un circuito de este
  tipo") y no dejaba hacerlo -- ni siquiera para casos legítimos, como
  poner un microondas en un TUG porque en esa obra no se justifica un
  circuito aparte. Ahora siempre se puede agregar; si no es del tipo
  habitual, queda un aviso visible (no bloqueante) en la tarjeta del
  circuito y una marca "⚠" junto al ítem en la lista, en vez de un mensaje
  que impide la acción. La selección por zona (sombrear un rectángulo)
  sigue filtrando sólo lo compatible, a propósito, para no barrer de más
  sin querer. También se bajó la severidad del aviso correspondiente
  ("familia_mezclada") de error a advertencia.
- **Agregar una caja a mano ya no es tipear texto libre.** En
  `circuitos.html`, el botón "Agregar elemento" abría 3 `prompt()`
  seguidos donde había que escribir a mano el tipo y el subtipo -- un
  tipeo distinto al esperado (una tilde de más, mayúscula/minúscula) no
  tira error, pero después no matchea con la lista de precios y esa línea
  desaparece en silencio del presupuesto. Ahora es un formulario con
  selects reales. Mismo arreglo en `revisor.html` (el selector de tipo al
  agregar una caja pasó de `prompt()` a un `<select>`).
  - Se sumó, en los dos lugares, un checkbox "es un agregado fuera del
    presupuesto original" -- las cajas marcadas así se cuentan aparte
    (`presupuesto.extras`, con un tag "auto" para distinguirlas de los
    extras cargados a mano) en vez de mezclarse con lo que ya se
    presupuestó al principio, así se pueden cobrar como extra.
  - Bug real encontrado al probar esto con Puppeteer: `circuitos.html`
    usaba una variable `FAMILIA` en dos lugares para filtrar qué elementos
    participan de circuitos, pero nunca estaba definida -- rompía la
    vista de lista plana (obras sin plano) apenas se la usaba. Corregido.
  - Probado de punta a punta contra un servidor real: una toma de
    microondas en un circuito TUG da advertencia (no error) y dejaba
    guardar; un elemento marcado extra aparece en `presupuesto.extras`
    con origen `computo_extra` en vez de en `presupuesto.items`.

## 0.27.0 — el esquema unifilar ahora se ve como un plano de verdad

- **Rediseño completo de la hoja de esquema unifilar** (agregada en 0.26.0),
  para que se parezca de verdad al formato de plano que suele pedir un
  cliente, con los mismos bloques:
  - Ficha de datos generales (tensión nominal, sistema, puesta a tierra,
    resistencia estimada, norma aplicada) arriba a la izquierda. Son
    valores estándar para el tipo de instalación residencial conectada a
    red que maneja esta app en Argentina (por eso ya asume AEA en todos
    lados: H07V-U, IUG/TUG/TUE, etc.) -- hoy no hay ningún campo para
    cargarlos obra por obra, así que si en algún momento se agregan, éste
    es el lugar natural para leerlos en vez de estos valores fijos.
  - Tabla de "Referencias" de verdad (con filas y encabezado), no una
    lista suelta.
  - Un ícono por circuito según su tipo (lamparita para iluminación,
    tomacorriente, termotanque, cocina, aire acondicionado, ducha, con
    reconocimiento por palabras clave en la descripción para los casos
    "TUE" que sin eso serían todos iguales) en vez de mostrar sólo texto.
  - Símbolos IEC más fieles: el interruptor termomagnético ahora es el
    símbolo de "llave abierta" (dos terminales y una diagonal) en vez de
    una cruz en un cuadrado, y el diferencial muestra "IΔn" adentro del
    cuadro en vez de sólo la letra griega.
  - Barra de tierra (PE) separada de fase/neutro, punteada, con el
    símbolo de jabalina en la punta -- y una segunda línea de PE a nivel
    de circuito, conectando la masa de cada uno, para que quede claro que
    comparten el mismo conductor de protección.
  - Notas al pie y un cuadro de título (obra, ubicación, tablero, fecha,
    quién lo hizo, con el logo si está cargado en Configuración) igual al
    de cualquier plano entregable.
  - Deliberadamente NO incluye una tabla de potencias por circuito (el
    "resumen de cargas" que trae un plano así): esta app hoy no carga
    ninguna potencia por circuito en ningún lado, y mostrarla habría sido
    inventar un número en vez de informarlo.
  - Se probaron a mano varias combinaciones al armar esto (sin
    diferencial, tablero recién creado sin ningún circuito todavía, sin
    bornera de tierra, un trifásico con 10 circuitos, uno con un solo
    circuito) mirando cada resultado renderizado, además de la prueba de
    punta a punta contra un servidor real. En el camino se encontraron y
    corrigieron dos bugs de layout reales (el ícono pisaba el texto de la
    térmica, y la etiqueta de la barra de neutro tocaba el primer
    interruptor en tableros con pocos circuitos) y uno de datos (la
    dirección de la obra se cortaba en el cuadro de título).
- **Bug real encontrado de paso: la letra griega y la raya larga no
  existen en la fuente base que usa PyMuPDF** ("hebo"/"helv") y quedaban
  como un punto suelto en vez de tirar error -- silencioso y fácil de no
  notar. Afectaba:
  - El símbolo Δ del diferencial en las hojas de conexionado y guía de
    tapa (ya estaban en el PDF desde antes de este cambio): ahora se
    dibuja a mano como un triángulo, igual que se hizo para el símbolo
    nuevo del unifilar.
  - El título "Tablero — {nombre} · conexionado/guía de tapa": la raya
    larga se reemplazó por el mismo separador "·" que ya usa el resto del
    título.
  - El símbolo Ω de la ficha de datos generales del unifilar: se
    reemplazó por el texto "ohm".
  - El guion de reemplazo ("—") en los campos vacíos del cuadro de título
    del unifilar y en el encabezado del PDF de Presupuesto ("Cliente: —"
    cuando no hay cliente cargado): se reemplazaron por un guion simple.

## 0.26.0 — nueva hoja de esquema unifilar en el PDF de Tablero, y el PDF de Routeo genera bastante más rápido todavía

- **Nueva hoja "esquema unifilar" en el PDF de Tablero.** Además de
  conexionado y guía de tapa, ahora `generar()` agrega una tercera hoja con
  la topología eléctrica clásica: alimentación desde medidor → interruptor
  termomagnético general → diferencial → barra de fase/neutro → una térmica
  por circuito, con su descripción (la misma de Circuitos, unificada en la
  versión anterior), corriente y sección. La puesta a tierra se dibuja como
  una bajada aparte con el símbolo de jabalina, separada de las barras de
  fase/neutro (en una instalación TT es un sistema aparte).
  - No inventa datos que la app no tiene: no hay potencia estimada por
    circuito, tipo de sistema de puesta a tierra, resistencia de jabalina ni
    norma aplicada, porque hoy no se cargan en ningún lado. El día de
    mañana que se agreguen esos campos, esta hoja es el lugar natural para
    mostrarlos.
  - El alto de la página se calcula de antemano según cuántas líneas ocupa
    la descripción más larga de los circuitos, en vez de dejar una hoja de
    tamaño fijo con espacio de sobra o de menos.
  - Se agregan tres símbolos nuevos reutilizables (`_simbolo_interruptor`,
    `_simbolo_diferencial`, `_simbolo_tierra`) con el mismo lenguaje visual
    (colores, trazos) que ya usan las otras dos hojas.
  - Probado generando el PDF a mano con varias combinaciones (sin
    diferencial, tablero recién creado sin ningún circuito todavía, sin
    bornera de tierra, un tablero trifásico con 10 circuitos) y mirando
    cada resultado renderizado -- ninguna combinación rompe, todas quedan
    legibles. También probado de punta a punta contra un servidor real:
    crear una obra, cargar circuitos, crear un tablero, sincronizarlo y
    descargar el PDF por la misma ruta que ya usaba el botón "Exportar
    PDF" de Tablero (sin tocar ese botón).
- **El PDF de Routeo genera todavía más rápido.** Además del cálculo de
  cruces (ya arreglado en la versión anterior), se encontró un segundo
  cuello de botella real: **la foto del plano se volvía a reescalar entera
  en cada una de las hojas** del PDF (la general, la detallada, y una por
  cada circuito) -- con una foto de varios megapíxeles (como una foto
  sacada con el celular) reescalar de nuevo en cada hoja es caro, y
  `makePdf()` genera siempre a la misma resolución (6000 px), así que el
  resultado de reescalarla es idéntico en las N hojas.
  - `canaliza.html`: `planCanvas()` ahora reescala el fondo una sola vez
    (queda en caché mientras no cambie el plano) y lo reutiliza con un
    blit directo en el resto de las hojas, en vez de volver a resamplear
    la foto original cada vez. `drawScene()` recibe un flag nuevo
    (`skipBase`) para no dibujar el fondo cuando ya lo dibujó
    `planCanvas()` aparte -- no cambia en nada el comportamiento del
    editor en pantalla, que sigue llamando a `drawScene()` como siempre.
  - Medido con Puppeteer sobre el código ya parcheado, con una foto
    sintética de 3200×4200 con textura (no un color plano, para que el
    costo de reescalado sea representativo): 20 circuitos pasó de 13.1s a
    5.2s, otra mejora de ~2.5x encima de la del cálculo de cruces. Sumando
    las dos mejoras, un proyecto grande debería andar entre 5 y 6 veces
    más rápido que antes de estos dos cambios.

## 0.25.0 — la obra abierta ahora es una pantalla propia (con Volver a Home), "Tablero principal" a secas se borra solo, y el PDF de Routeo genera bastante más rápido

- **El detalle de una obra ya no es un modal, es una pantalla propia:
  `obra.html?obra=<id>`.** Antes, al hacer clic en una obra desde Home se
  abría una ventanita (overlay) con los módulos; entrar a cualquier módulo
  y tocar "Volver" te mandaba siempre al Home, obligando a volver a buscar
  la obra en la lista. Con muchas obras esto se vuelve tedioso.
  - Se creó `web/obra.html`, con el mismo contenido que antes vivía en el
    modal de `index.html` (resumen, plano, los 4 módulos, subir/bajar/
    borrar), pero como pantalla completa navegable por URL.
  - `index.html`: el clic en una tarjeta de obra ahora navega a
    `/obra.html?obra=<id>` en vez de abrir el modal. Se sacó todo el
    código del modal de detalle que quedó sin uso (`abrirDetalle`,
    `pintarBloques`, `pintarPlano`, etc. -- ahora viven en `obra.html`).
  - `circuitos.html`, `tablero.html`, `canaliza.html`, `presupuesto.html`:
    el botón "Volver" ahora manda a `/obra.html?obra=<OBRA_ID>` en vez de
    `/` (Home) -- así entrar y salir de un módulo no te saca del contexto
    de la obra que estás trabajando.
  - `revisor.html` también actualizado, aunque hoy sólo se llega ahí desde
    `obra.html` (antes el modal), no cambia el flujo real, sólo el destino
    del botón.
  - `precios.html` (la lista de precios global, no depende de una obra)
    sigue volviendo a Home, porque no tiene sentido "asociarla" a ninguna
    obra en particular.
  - Probado con Puppeteer contra un servidor real: Home → obra.html →
    cada uno de los 4 módulos → Volver, confirmando en cada paso que la
    URL es la esperada y que ninguna vuelve al Home salvo desde
    `obra.html` misma.
- **"Tablero principal" a secas (el que quedaba de antes de separar la
  semilla en monofásico/trifásico) ahora se borra solo.** No hay nada en
  el código que lo "reagregue" -- lo que pasaba es que si se borraba a
  mano en `precios.html` sin darse cuenta de guardar (o si quedaba en
  datos viejos), seguía apareciendo. Ahora `precios.py` tiene una lista
  chica de ítems puntuales obsoletos (por ahora sólo éste) que se eliminan
  solos cada vez que se lee la lista de precios, sin depender de acordarse
  de borrarlo a mano. Probado con una lista de precios armada a mano con
  el caso exacto: al levantar el servidor, desaparece; "Tablero principal
  monofásico/trifásico" (los que sí hay que tener) quedan intactos.
- **El PDF de Routeo genera ~2 a 2.4x más rápido cuando hay varios
  circuitos.** El motivo real: por cada hoja del PDF (la general, la de
  cableado detallado, y una por cada circuito tildado) se volvía a
  calcular `findCrossings()` -- que recorre TODOS los cruces de TODO el
  proyecto y cuesta del orden de tramos² -- aunque el resultado es
  exactamente el mismo para cualquier hoja de un mismo PDF. Con muchos
  circuitos, ese cálculo se repetía una vez por cada hoja en vez de una
  sola vez.
  - `canaliza.html`: `makePdf()` ahora calcula los cruces una sola vez al
    principio y se los pasa a `planCanvas()` en las 3 hojas que lo usan,
    en vez de que cada una los recalcule por su cuenta. `planCanvas()`
    sigue calculándolos ella misma si no se los pasan (para no romper
    ningún otro uso futuro).
  - No cambia el resultado visual del PDF -- es exactamente el mismo
    cálculo, sólo que se hace una vez en lugar de N veces.
  - Medido con Puppeteer sobre proyectos sintéticos (usando el hook
    `window.canalizaDebug` para inyectar circuitos/tramos y llamar
    `planCanvas()` real de este archivo, antes/después del cambio): con
    20 circuitos, 5.2s → 2.15s (2.41x); con 35 circuitos, 6.0s → 2.9s
    (2.07x). El resto del tiempo es dibujar y comprimir a PNG cada hoja a
    resolución alta (6000 px), que no se tocó -- si en algún momento hace
    falta exprimir más, ahí quedaría el próximo lugar para mirar, bajando
    la resolución de las hojas por circuito (que no necesitan tanto
    detalle como la hoja general) a cambio de algo de nitidez.

## 0.24.1 — categorías huérfanas en la lista de precios corregidas, y la descripción de circuito ahora se lee y edita también desde Tablero

- **Bug real encontrado: "Tomas" vs "Tomacorrientes"**. `precios.html` sólo
  pinta las categorías de la lista fija `CATEGORIAS`; cualquier ítem que
  tuviera guardada una categoría vieja o mal tipeada (como
  `"Tomacorrientes"`, en vez de `"Tomas"`) quedaba invisible ahí -- no se
  podía ver ni tocarle el precio. Pero el combobox de "agregar de la lista
  de precios" en `presupuesto.html` no filtra, así que ahí sí aparecía, como
  un grupo aparte llamado "Tomacorrientes". Resultado: la lista de tomas
  especiales existía y tenía precio, pero era imposible editarla desde
  `precios.html`, que es justo lo que se reportó.
  - `precios.py`: `_completar_faltantes()` ahora corrige la categoría de un
    ítem conocido (matcheado por nombre exacto contra la semilla) si quedó
    en un valor que ya no existe en `CATEGORIAS` -- sólo en ese caso, nunca
    si el usuario lo reclasificó a mano a otra categoría válida. Se probó
    con una lista de precios reconstruida a mano con el caso exacto
    reportado (`Tomacorriente común`, las 3 `Toma especial - ...` y los
    artefactos bajo `"Tomacorrientes"`/`"Puntos"` en vez de
    `"Tomas"`/`"Iluminación"`): al levantar el servidor se realinean solas.
  - `precios.html`: además, como defensa, ya **no oculta ninguna categoría**
    aunque no la reconozca -- la muestra al final con una etiqueta "SIN
    CATALOGAR" para poder reclasificarla con un clic, en vez de que vuelva a
    desaparecer en silencio si este bug se repite por otra vía.
  - Se agregó una etiqueta "POSIBLE DUPLICADO" junto a cualquier ítem cuyo
    nombre se repita exactamente en otro (por ejemplo, un `"Tablero
    principal"` suelto que quedó de antes de separar la lista en
    monofásico/trifásico) -- no se borra solo (regla de oro), pero ahora se
    nota para que se pueda borrar a mano.
  - El botón "Agregar ítem" de `precios.html` ya no acepta una categoría
    tipeada a mano que no matchee ninguna de la lista válida (eso es lo que
    generaba el problema en primer lugar) -- si no matchea, cae a "Otros".
  - `presupuesto.html`: el combobox de "agregar de la lista de precios"
    ahora agrupa en el mismo orden que `precios.html` (conocidas primero,
    en orden fijo), para que las dos pantallas se vean consistentes entre
    sí. Probado con Puppeteer: los mismos grupos, mismas cantidades, mismo
    orden en las dos pantallas.
  - Se confirmó que `presupuesto.sugerir_items()` (matching automático
    desde el plano) sigue sin avisos después del cambio -- el fix sólo
    toca `categoria`, nunca `item` (el nombre, que es lo que usa
    `EQUIVALENCIAS` para matchear).
- **Bug real encontrado: la descripción de un circuito no se veía desde
  Tablero**. El panel de detalle de una térmica en `tablero.html` mostraba
  únicamente `dispositivo.descripcion` (un campo propio del dispositivo),
  nunca `circuito.notas` (la descripción que se carga en Circuitos) -- por
  eso, al seleccionar una térmica cuyo circuito ya tenía descripción, el
  campo aparecía vacío, dando a entender que no había ninguna.
  - Ahora, si la térmica está atada a un circuito (`circuitoId`), el campo
    "Descripción" del panel de Tablero lee y edita directamente
    `circuito.notas` -- la misma clave que ya se editaba en Circuitos, sin
    un campo paralelo. Los dispositivos sin circuito (térmica general,
    diferencial, protector, bornera) siguen usando su propio
    `descripcion`, como ya funcionaba desde 0.24.0.
  - `contrato.py`: se agregó una migración chica y segura
    (`_consolidar_descripcion_dispositivos()`, corre en `normalizar()`, o
    sea en cada lectura/guardado) que, si un dispositivo viejo ya tenía su
    propia `descripcion` de antes de este cambio, la traslada a
    `circuito.notas` en vez de perderla (sin pisar una que el usuario ya
    haya cargado ahí).
  - `pdf_tablero.py`: la guía de tapa ahora usa la misma prioridad -- para
    un dispositivo con circuito, siempre `circuito.notas`, nunca el
    `descripcion` suelto del dispositivo -- para que PDF, Tablero y
    Circuitos muestren siempre lo mismo.
  - Probado con Puppeteer contra un servidor real: se creó un circuito con
    descripción ("Iluminación cocina"), se lo asignó a una térmica de
    tablero, y al seleccionarla en `tablero.html` el campo mostró el valor
    correcto con la etiqueta "Descripción del circuito (misma de
    Circuitos)". Se probó también el camino de edición (escribir en el
    campo desde Tablero) y se confirmó en `obra.json` que actualiza
    `circuito.notas`, no un campo aparte. Se generó el PDF del tablero, se
    renderizó con PyMuPDF y se miró: la guía de tapa muestra la descripción
    correcta debajo de la térmica.

## 0.24.0 — bug crítico de precios corregido (fallaba en silencio), descripción propia en protecciones, y aviso visible cuando falta un ítem

- **Sobre "de dónde salieron los precios"**: los valores de la semilla
  (`SEMILLA` en `precios.py`) son estimaciones de referencia que armé yo,
  no vienen de ninguna lista real ni de un proveedor -- son un punto de
  partida para no arrancar en $0, pensados para ajustarse a los precios
  reales de plaza. Esto ya estaba así desde el principio del proyecto, no
  cambió en esta entrega.
- **Bug crítico real, encontrado y corregido**: `sugerir_items()` armaba el
  presupuesto buscando cada ítem por nombre EXACTO contra la lista de
  precios, y si no encontraba ninguno de los nombres esperados, **omitía
  esa línea en silencio** -- sin ningún aviso. Si alguien borraba o
  renombraba un ítem crítico en la lista de precios (o el nombre no
  coincidía letra por letra, que es justo lo que pasó con "Tomacorriente
  doble" en la entrega anterior: en el mapeo decía sólo "Tomacorriente
  doble" pero el nombre real en la lista es "Tomacorriente doble (dos bocas
  en una caja)"), esa cantidad detectada en el plano desaparecía del
  presupuesto sin que nadie lo notara. Ahora `sugerir_items()` devuelve
  también una lista de avisos, y Presupuesto los muestra en un cartel bien
  visible arriba de todo ("Falta este ítem en la lista de precios: ...").
  Probado el caso exacto que se reportó: con la lista de precios real,
  ahora matchea bien y no hay avisos; con un ítem sacado a propósito de la
  lista, aparece el aviso en vez de desaparecer la línea.
- **El cómputo de "toma común" ahora prioriza "Tomacorriente doble"**: en
  una instalación real la boca que se extrae del plano como toma
  "genérica" casi siempre es una caja con tomacorriente doble, no uno
  simple -- se corrigió el mapeo para que tome ese precio primero,
  cayendo a "Tomacorriente común" sólo si "Tomacorriente doble" no
  existiera en la lista.
- **Descripción propia en térmica general, diferencial, protector y
  bornera de tierra**: nuevo campo en el panel de cada dispositivo del
  Tablero (no sólo en los circuitos), para casos como "Térmica general",
  "Diferencial principal 40A", "Puesta a tierra", que no están atados a un
  circuito. La guía de tapa del PDF usa esta descripción propia cuando
  existe, y si no, cae a la del circuito asignado (como antes).

## 0.23.5 — descripción de circuito en varios renglones y en negrita en la guía de tapa, térmicas más separadas ahí, y más variedad de tomas en la lista de precios

- **La descripción de circuito ya no se corta**: en vez de truncar a una
  sola línea corta, `_texto_multilinea()` la envuelve en hasta 3 renglones
  (con "…" si de verdad no entra en esas 3). Se ve en negrita y bastante más
  grande que antes -- es lo más importante de esta hoja, según se pidió.
- **Térmicas más separadas, sólo en la guía de tapa**: esta hoja no tiene
  cables que necesiten espacio para pasar por atrás (esa es la razón por la
  que se separaron en la hoja de conexionado), así que se le dio su propia
  escala horizontal, un 45% más ancha entre térmica y térmica, pensada
  puntualmente para darle lugar a la descripción. La hoja de conexionado no
  se tocó.
- **Más variedad en "Tomas"** en la lista de precios: tomacorriente doble,
  con tapa IP44 (exterior/húmedo), con protección para niños, USB + 220V, y
  trifásica industrial. Se revisó primero cómo Presupuesto matchea los
  nombres extraídos del plano contra la lista (por nombre exacto, ver
  `EQUIVALENCIAS` en `presupuesto.py`) antes de tocar nada — los 4 nombres
  de los que depende ese cómputo automático ("Tomacorriente común" y las 3
  "Toma especial - ...") quedaron intactos; lo nuevo son ítems adicionales
  para elegir a mano desde el combobox de Presupuesto, no reemplazos.
  Probado: el cómputo automático desde elementos del plano sigue resolviendo
  cantidades y precios correctamente después del agregado.

## 0.23.4 — conectores alineados y siempre borrables, descripción por circuito, y la guía de tapa emula el tablero real

- **Conector de fase alineado con el de neutro**: el cuerpo de cualquier
  conector ahora se apoya siempre a la misma altura (tomando la barra de
  arriba, neutro, como referencia) — antes cada uno colgaba de su propia
  barra, y como la de fase está más abajo, quedaban a distinta altura. La
  patita hacia la barra de fase es un poco más larga, pero el cuerpo queda
  parejo con el de neutro.
- **Causa real de "a veces no puedo borrar un conector", encontrada**: los
  cables se dibujaban (y eran clickeables) *después* que los conectores, y
  el área de clic de un cable es bastante ancha (14px, para que sea fácil
  tocarlo) y sigue todo su recorrido -- como un cable siempre arranca justo
  en el terminal de un conector, esa franja ancha tapaba el clic del
  conector exactamente en los casos en que más importa: cuando el conector
  ya tiene un cable enganchado, que es el uso normal. Se invirtió el orden:
  ahora los conectores (y los peines) se dibujan después de los cables, así
  su marca más chica y precisa gana el clic en ese punto exacto. El cable
  se sigue pudiendo clickear en cualquier otro tramo de su largo. Probado
  justo con ese caso (conector con un cable ya enganchado): antes no se
  podía seleccionar para borrar, ahora sí.
- **Descripción por circuito**: nuevo campo en Circuitos ("ej: Iluminación
  cocina"), debajo de la sección/protección de cada uno. Se guarda en el
  campo `notas` que ya existía en el modelo de datos pero nunca se mostraba
  en ningún lado.
- **La guía de tapa del PDF de Tablero ahora muestra esa descripción como
  etiqueta** debajo de cada térmica, y **tiene un enmarcado tipo gabinete
  real** (marco grueso con tornillos en las cuatro esquinas), para que la
  hoja se sienta como el tablero físico y no sólo un diagrama. Las
  etiquetas se acotan al ancho de su propia térmica para no superponerse
  con la del vecino cuando están pegadas (el caso más común).

## 0.23.3 — polaridad automática (nada de elegirla a mano), y "carga" bien entendida: el cuerpo siempre va arriba del peine

- **Bug real encontrado**: el selector de polaridad (fase/neutro) que se
  agregó en la entrega anterior nunca se conectó a nada -- el clic sobre la
  barra del peine ya traía la polaridad correcta (de qué barra se tocó),
  pero el código seguía leyendo el valor del selector en vez de usarla. Por
  eso un conector colocado sobre la barra de neutro salía igual marrón.
  **Se sacó el selector por completo**: la polaridad ahora es automática,
  la decide sola la barra que se toque (celeste sobre neutro, marrón sobre
  fase) -- ya no hay nada que elegir a mano para eso.
- **"Carga superior/lateral" estaba mal entendida**: no es de dónde se
  monta el cuerpo del conector (siempre arriba del peine, nunca al
  costado) -- es hacia dónde sale el cable real desde ese cuerpo: derecho
  hacia arriba (carga superior) o hacia el costado (carga lateral). Se
  corrigió la geometría en el editor y en el PDF: el cuerpo se apoya
  siempre en el mismo lugar sobre la barra; sólo cambia la patita que sale
  de él.
- Probado en navegador real y en el PDF: un conector tocando la barra de
  neutro sale celeste solo, sin elegir nada; uno con carga lateral y otro
  con carga superior sobre el mismo peine muestran ambos cuerpos montados
  igual, con la patita saliendo para el costado o para arriba según
  corresponda.

## 0.23.2 — la causa real de "fase/neutro/tierra siempre superpuestos" encontrada y corregida, y el conector vuelve a tener diseño de dispositivo

- **Causa real de la superposición, encontrada**: la separación en carriles
  que ya existía (0.22.0) excluía a propósito el primer y el último tramo de
  cada cable, para no mover los extremos de su terminal exacta. Pero el
  caso MÁS COMÚN de todos -- varios conductores (fase, neutro, tierra) que
  salen del MISMO punto de origen (una entrada de caño) hacia destinos
  distintos -- comparte justamente ESE primer tramo entero. Al excluirlo,
  ese caso nunca se separaba: quedaban exactamente uno encima del otro
  durante todo el tramo compartido, tal como se ve en el PDF adjuntado.
  Ahora se consideran todos los tramos, incluidos el primero y el último —
  se acepta que el extremo quede a un par de puntos del centro exacto de la
  terminal (el propio dibujo de la terminal ya lo disimula) a cambio de que
  los conductores dejen de superponerse. Corregido en el PDF y, de paso,
  agregado por primera vez del lado del editor web (`separarParalelos()` en
  JS, calcada de `_separar_paralelos()` en Python) -- no existía ahí
  todavía, aunque el editor a veces disimulaba mejor la superposición.
  Probado con el caso exacto (fase y neutro bajando del mismo caño de
  entrada al mismo dispositivo): antes, una encima de la otra; ahora, dos
  líneas paralelas separadas desde justo debajo del punto de entrada, en
  los dos lugares.
- **El conector vuelve a tener diseño de dispositivo**: la simplificación de
  la entrega anterior (un círculo liso) sacó de más — quedaba prolijo de a
  uno, pero abstracto, sin parecerse a una pieza real, y además varios
  cerca uno del otro se veían como un amontonamiento de puntitos. Se
  rediseñó como un cuerpo rectangular sólido con un tornillo simple en el
  medio (como una bornera real), manteniendo la corrección de fondo (nada
  de relleno transparente ni capas superpuestas que dejen ver un nodo de
  más) pero sin perder el aspecto de pieza reconocible.

## 0.23.1 — selectores en vez de escribir a mano, borrado por selección + Delete, conector rediseñado limpio, y saltos de cruce más chicos

- **Elegir fase/neutro y carga superior/lateral ahora es con dos selectores**
  al lado del botón "Conector de peine" — no hay que escribir nada a mano.
  Quedan visibles mientras la herramienta está activa, y se pueden cambiar
  entre un conector y el siguiente sin reabrir nada.
- **Borrar una conexión (peine o conector) es: clic para seleccionarla,
  Delete para borrarla** — sacado el cartel de confirmación en el momento,
  mismo criterio que ya se usaba para los cables. La conexión seleccionada
  se resalta (el peine con un borde de color; el conector con un anillo).
- **Causa del "nodo de más" en el conector, encontrada y corregida**: el
  diseño anterior dibujaba un círculo sólido *debajo* del ícono, y como el
  cuerpo del ícono tenía relleno semi-transparente (para que se note el
  color sin tapar del todo), ese círculo se veía transparentar por encima,
  pareciendo un nodo extra flotando sobre el dibujo. El conector se rediseñó
  completo: un solo círculo sólido del color de la polaridad con una ranura
  blanca simple — sin capas superpuestas, sin partes de más.
- **Saltos de cruce más chicos** (de 5pt a 2.6pt de radio, en el editor y en
  el PDF): antes, cuando varios cables corrían casi pegados y cada uno
  cruzaba la misma línea, sus saltos se amontonaban en una mancha borrosa.
  Con saltos más chicos, cada cruce queda limpio y distinguible aunque haya
  varios juntos. Se revisó a fondo la lógica de qué cable salta y cuál seguí
  derecho (`_calcular_saltos`/`calcularSaltos`): sólo uno de los dos salta
  por cada cruce puntual, nunca los dos a la vez — lo que se veía "feo" era
  el tamaño acumulado de varios saltos reales y correctos, muy juntos; con
  el tamaño reducido, ese amontonamiento deja de notarse.
- Probado en navegador real: conector creado con los selectores (sin ningún
  `prompt()`), clic + Delete lo borra sin cartel, diseño limpio confirmado
  visualmente. Reproducido un cruce con 5 cables paralelos sobre la misma
  línea (como en la foto): cada uno muestra su propio salto, chico y nítido,
  sin amontonarse.

## 0.23.0 — conectores de peine rediseñados de cero (libres, con cable a mano), y más espacio entre térmicas

- **Se eliminó el sistema de "conector al piso siguiente" (puente)** por
  completo -- `crear_puente`, su endpoint, su dibujo, todo. En su lugar,
  **conector de peine** (`conectorPeine`): se apoya sobre un peine, en la
  posición exacta donde el usuario haga clic a lo largo de la barra (ya no
  se centra solo), de dos tipos según de dónde entra el cable real (foto de
  referencia del usuario): **superior** (patita hacia arriba) o **lateral**
  (patita hacia el costado). El color del cuerpo ya sigue siendo el de la
  polaridad (marrón fase / celeste neutro).
- **El conector queda como un extremo más de la herramienta de "Cable"
  normal**: desde su patita se traza a mano el conductor hacia donde haga
  falta (otro conector en otro peine, una térmica, un caño...), con la
  misma libertad de ruteo (puntos intermedios incluidos) que cualquier otro
  cable -- ya no es un trazo recto y fijo calculado solo por la app.
- **Más espacio entre térmicas**: el margen a los costados de cada una casi
  se duplicó (de ~9% a ~16% de la celda por lado), tanto en el editor como
  en el PDF, para que el hueco por donde se ve pasar un cable sea más claro.
- **Importante — no hay migración automática**: un tablero que ya tuviera
  conectores del sistema viejo los va a mostrar rotos (el nuevo renderizador
  espera campos distintos). Hay que borrarlos y volver a colocarlos con el
  conector nuevo; los peines, térmicas y demás cableado no se ven afectados.
- Probado en navegador real: conector superior de fase colocado fuera del
  centro del peine (en el punto exacto donde se clickeó), conector lateral
  de neutro en otro piso, y un cable trazado a mano desde un conector hacia
  el peine con la herramienta genérica -- confirmado también en el PDF
  generado con el mismo tablero, coherente con lo que se ve en el editor.

## 0.22.1 — los conectores al piso siguiente ahora se anclan de verdad a los peines, coloreados por polaridad, y las térmicas se separan para ver por dónde corren los cables

- **Causa del "desconectado"**: el conector (puente) arrancaba desde un punto
  flotante debajo de la fila de térmicas del piso de origen, y su posición
  X no necesariamente coincidía con el ancho real del peine de destino —
  visualmente parecía salir de la nada y terminar en la nada.
- **`crear_puente` rediseñado** (`app/tablero.py`): ahora exige un peine ya
  puesto en el piso de origen y otro en el de destino (ya no acepta una
  posición libre). La posición se calcula sola, del centro de cada peine.
  Si falta alguno, avisa en vez de dejar algo mal puesto.
- **Geometría corregida** (`web/tablero.html` y `app/pdf_tablero.py`): el
  conector arranca exactamente sobre la barra del peine de origen y termina
  exactamente sobre la del peine de destino, atravesando en el medio la fila
  de térmicas del piso de origen.
- **"Pasa por atrás" gratis**: la app ya dibuja las térmicas encima del
  cableado (para taparlo a propósito); al extender el conector para que
  cruce toda la fila, automáticamente queda tapado detrás de cada térmica y
  reaparece en los huecos, sin necesitar lógica nueva.
- **Huecos reales entre térmicas**: se agregó un margen visible a los
  costados de cada térmica (antes ocupaban la celda entera, pegadas unas a
  otras) tanto en el editor como en el PDF, para que el efecto anterior
  tenga dónde asomar.
- **Color por polaridad**: el cuerpo del conector (antes blanco con borde
  oscuro) ahora se pinta con el color de fase (marrón) o neutro (celeste).
  Cuando fase y neutro bajan entre el mismo par de peines quedaban
  exactamente superpuestas la mayor parte del recorrido — se separaron unos
  px al costado para poder distinguirlas.
- El nodo/terminal para conectar un cable ya existía (`data-con-click` +
  `lado`/`polaridad`); con la geometría corregida ahora queda en el lugar
  correcto para engancharle un cable hacia otro conector.
- Probado en navegador real y en el PDF con el mismo tablero (peines de
  distinto ancho en cada piso): ambos extremos quedan pegados a su peine,
  fase y neutro se distinguen, y el cable se ve pasar por el hueco entre las
  dos térmicas del medio. Sin regresiones en el cableado de la bornera PAT
  ni en la separación de cables paralelos ya arregladas antes.

## 0.22.0 — cables del tablero separados en carriles, y vista previa de PDF en Tablero, Presupuesto y Routeo

- **Cables que comparten corredor ya no se dibujan encima uno del otro**:
  cuando varios cables corren un tramo por el mismo lugar (misma coordenada,
  rangos que se superponen — típico en el corredor entre pisos, donde el
  orden de entrada de los circuitos no coincide con el orden de las
  térmicas), `_separar_paralelos()` los corre en paralelo en carriles
  parejos. Sólo desplaza los tramos "del medio" de cada cable, nunca el
  primero ni el último, así los extremos siguen enganchando exacto en cada
  terminal. Probado reproduciendo el patrón real (8 circuitos con orden de
  entrada distinto al de las térmicas): antes era una maraña ilegible, ahora
  cada cable se puede seguir individualmente. No afecta el caso simple (sin
  cables superpuestos), que se ve exactamente igual que antes.
- **Vista previa antes de descargar, en los tres lugares donde se genera un
  PDF** (Tablero, Presupuesto, Routeo): se arma el PDF y se muestra en un
  visor adentro de la app; recién ahí aparece "Descargar…", que usa el
  selector nativo de ubicación del sistema operativo cuando el navegador lo
  soporta (Chrome/Edge), y si no, la descarga común. Tablero y Presupuesto
  ahora piden el PDF al servidor como archivo en memoria en vez de navegar
  directo a la URL; Routeo arma el PDF en el navegador (como ya hacía) y
  ahora lo muestra antes de guardarlo, sin pedir nada al servidor. Probado
  en los tres módulos: el visor abre con el PDF correcto y el cierre limpia
  la memoria usada.
- Quedó anotado en el README, como backlog, el pedido de un PDF consolidado
  de entrega (routeo + tablero + materiales, con lugar para módulos futuros
  como automatizaciones) para encarar más adelante.

## 0.21.3 — la causa real del PDF de tablero cortado, y una red de seguridad para que no vuelva a pasar

- **Causa real encontrada**: no era (sólo) la bornera. Cuando el usuario
  endereza un cable a mano en el editor interactivo (arrastra un punto
  intermedio para esquivar otro cable), ese punto se guarda en los píxeles
  de ESE editor — que usa una escala mucho más grande (`celda=64`) pensada
  para clickear cómodo con el mouse. El generador del PDF usaba esos mismos
  números tal cual, pero su propia escala es `celda=34`. Resultado: cualquier
  cable con un tramo enderezado a mano terminaba dibujado muy lejos de donde
  correspondía — a veces bien afuera de la hoja, cortando todo lo que
  estuviera después. Esto explica por qué el arreglo anterior (la bornera)
  no alcanzó: era un bug real, pero no el único, y no el más frecuente en un
  tablero con varios cables que se cruzan y hay que acomodar a mano.
- **`_ruta_a_pdf()`**: convierte cada punto de ruta manual de píxeles del
  editor a la posición lógica que representa (boca en X; piso + fracción en
  Y) y lo reconstruye con la geometría propia de esta hoja. Probado con un
  cable enderezado a mitad de la fila del General: en el PDF aparece
  exactamente ahí, no desplazado.
- **Red de seguridad, además de la corrección**: after de armar la hoja,
  ahora se mide dónde termina *todo* lo que realmente se va a dibujar
  (dispositivos, peines, puentes, cables con sus rutas ya convertidas) y si
  algo cae más allá de lo pensado, la hoja se agranda para que entre —
  nunca más se corta contenido, así aparezca en el futuro algún caso no
  contemplado. Probado a propósito con un punto absurdo (5000,5000): la
  hoja creció para cubrirlo en vez de cortarlo. En el caso normal (sin
  ningún error) esto no agranda nada — se probó que la hoja da exactamente
  el mismo tamaño que antes.
- Nota: la "guía de tapa" (página 2) comparte la geometría con la de
  conexionado, así que si algún cable puntual estira la hoja de
  conexionado, la de tapa queda con el mismo tamaño (un poco más de margen
  en blanco alrededor de las térmicas) — no afecta la corrección, sólo el
  ajuste fino en ese caso puntual.

## 0.21.2 — PDF de tablero cortado por el borde (bornera PAT), "Volver" en Tablero, y combobox de precios en Presupuesto

- **Bug encontrado y corregido: el PDF de conexionado del tablero salía
  cortado por la derecha** cuando había una bornera de tierra (PAT) con
  cables en más de un terminal. Causa: `_punto_endpoint()` en
  `pdf_tablero.py` calculaba la posición de cada terminal de la bornera
  igual que en una térmica común (el número de terminal se sumaba como
  desplazamiento *horizontal*, una celda entera por terminal) — pero la
  bornera dibuja sus 6 terminales apilados *verticalmente*, todos en el
  mismo X (ver `_bornera()`). El resultado: un cable al 2º, 3º... terminal
  de la PAT se calculaba varias celdas a la derecha de donde está el
  dispositivo, y como el ancho de la hoja (`_Geom.ancho`) no contempla ese
  corrimiento, el tablero entero quedaba cortado a partir de ahí. Se
  corrigió replicando la geometría real de la bornera (mismo X, Y por fila).
  Reproducido con un tablero de prueba con la misma composición que el
  reportado (general + diferencial + protector DPS + PAT, TUG1/TUG2/IUG1/IUG2,
  TUE1-4, cables a los 6 terminales de la PAT) y confirmado que el PDF sale
  completo, sin cortes.
- **"Volver" en Tablero** llevaba a Circuitos; ahora va al listado de obras,
  igual que en Revisor y Circuitos.
- **Combobox de precios en Presupuesto**: en "Extras y adicionales" ahora se
  puede elegir un ítem ya cargado en la lista de precios (agrupado por
  categoría, con el precio vigente visible antes de elegir) en vez de
  tipearlo de cero. Se agrega con nombre, unidad y precio ya completos. El
  botón "+ Personalizado" se mantiene para lo que no está en la lista.

## 0.21.1 — retornos que comparten caño ya se distinguen por color, hojas de tomas con conductores reales, y más resolución para digital

- **Retornos múltiples por el mismo caño, ahora distinguibles**: si dos o
  más luces con retorno simple (o dos o más combinadas) comparten un caño,
  antes se dibujaban del mismo color y eran indistinguibles a simple vista.
  Ahora cada una toma un tono de una escala: retorno simple blanco → gris
  medio → gris oscuro; combinada amarillo → mostaza → ocre oscuro (hasta 3
  tonos, alcanza para cualquier instalación normal; de haber una 4ª se
  repite el tono más oscuro). El orden lo da la letra de la luz dentro del
  circuito, así que la primera luz agregada mantiene siempre el tono
  original (blanco/amarillo). Fase, neutro y tierra no cambian. Probado:
  luz A → blanco (`#e9e9e9`), luz B → gris medio (`#aeaeae`).
- **Las hojas de circuito de tomas/especiales ahora muestran sus
  conductores reales** (fase/neutro/tierra) dentro del caño, igual que ya
  pasaba en la hoja general y en las de iluminación — antes esto sólo se
  activaba para circuitos de iluminación (`detailed:true` estaba
  condicionado a `c.kind==="iluminacion"`, sin razón para excluir al resto).
  Probado renderizando la hoja de un circuito de tomas: se ven los 3
  conductores de colores dentro del caño.
- **Más resolución, pensado para digital** (esta app es para pantalla, no
  para imprimir): la imagen base del plano pasa de calibrarse a `zoom=2` a
  `zoom=3` (más nítida al hacer zoom, tanto en el editor como en el PDF);
  las hojas del PDF suben de `res:3200/4800` a `res:6000` parejo en todas, y
  la hoja general pasa de JPEG a PNG (sin pérdida) igual que ya hacían las
  hojas detalladas — evita el "corrimiento" de color de JPEG en líneas
  finas al hacer zoom. De paso se corrigió que el `zoom=2` de la URL del
  plano estaba hardcodeado por separado en `server.py` y en
  `canalizacion.py` (`ZOOM_PLANO`); ahora `server.py` lee el valor de
  `canalizacion.py`, una sola fuente de verdad.
- Se agregaron `planCanvas`, `wireHex` y `conduitConductors` a
  `window.canalizaDebug` (sólo lectura), para poder inspeccionar el
  render exacto que va a un PDF sin tener que generar el PDF completo.

## 0.21.0 — Routeo: ortogonalidad real, reasignación de circuito con sync a Circuitos, autoguardado al servidor, y limpieza de la UI integrada

Se renombra el módulo a **Routeo** en todo lo visible (título, tarjeta en
`index.html`, encabezado del PDF). Internamente sigue siendo
`canalizacion.py` / `obra.canalizacion` / `/canaliza.html` — cambiar eso
implicaría tocar rutas, `almacen.py` y el contrato de `obra.json` sin
ningún beneficio para el usuario, así que se dejó igual a propósito.

- **Ortogonalidad real, incluso con cajas fuera de grilla**: `orthoPoint()`
  calculaba el punto exacto respecto al anterior pero después
  `snapToGrid()` redondeaba los dos ejes, así que un tramo que arrancaba de
  una caja extraída (casi nunca cae justo en la grilla) terminaba en
  diagonal. Ahora el eje que coincide con el punto anterior queda siempre
  exacto; sólo el otro eje se redondea. Además, al cerrar un tramo contra
  una caja que no queda alineada con el último punto, se inserta solo el
  codo a 90° que hace falta (`draftHopTo()`), tanto al confirmar el clic
  como en la vista previa mientras se mueve el mouse. Probado con dos cajas
  fuera de grilla (T1 y T2, separadas 40×40 px) conectadas directo y con un
  punto intermedio a mano alzada: todos los tramos dieron ortogonales, con
  los extremos exactos sobre las cajas.
- **Las cajas extraídas ya no se pueden arrastrar** — su posición es la
  real relevada en el módulo Plano, no un punto libre para reacomodar.
- **Reasignar el circuito de una caja, con sync real a Circuitos**: el panel
  de cada caja tiene ahora un selector de "Circuito". Al cambiarlo, el color
  del borde, la etiqueta y el resaltado se actualizan en vivo (se resuelven
  contra `S.circuits` por `circuitId`, no quedan horneados en el nodo). Al
  guardar (manual o automático), el servidor aplica la reasignación sobre
  `obra.circuitos` — saca el elemento del circuito viejo y lo agrega al
  nuevo — así el módulo de Circuitos refleja el cambio. Probado de punta a
  punta: reasignada una llave sin circuito a IUG1 en Routeo, confirmado por
  API que `obra.circuitos["IUG1"].elementos` la incluye, sin tocar el botón
  Guardar (llegó por el autoguardado).
- **Autoguardado real contra el servidor**: Canaliza ya autoguardaba en
  `localStorage` del navegador en cada cambio (debounce de 900ms); ahora ese
  mismo disparador también guarda en la obra (`window.fyGuardarAuto`, un
  único hook agregado a `doAutosave()`, sin tocar su lógica de guardado
  local). El guardado manual pasa a llamarse simplemente "Guardar".
- **Botón "Reiniciar"**: borra todos los tramos y el cableado ya trazados;
  las cajas y los circuitos quedan igual. Probado: de 1 tramo pasa a 0, las
  4 cajas y los 2 circuitos no se tocan.
- **Botón "Volver"**, mismo criterio que el resto de los módulos (vuelve a
  `/`).
- **Resaltado de cajas por circuito activo mientras se rutea**: con la
  herramienta "Tramo de caño" activa, las cajas que pertenecen al circuito
  seleccionado se destacan con un halo de su color. Verificado por muestreo
  de píxeles: el halo da exactamente el color hex del circuito activo, y no
  aparece en cajas de otro circuito.
- **Limpieza de la UI integrada**: se ocultan "Abrir plano", "Guardar
  proyecto", "Abrir proyecto", "Nuevo proyecto" y "Calibrar" (top y en la
  lista de herramientas) — el plano, los circuitos y la escala los maneja el
  resto de la app. Si todavía no hay plano extraído, el cartel vacío ya no
  ofrece subir uno a mano: indica que hay que extraerlo en el módulo Plano.
  Si la escala no está calibrada, el chip existente ("Sin escala") queda
  como única leyenda — no se agregó nada nuevo ahí, sólo se sacó el botón
  para recalibrar a mano.
- Se agregó `window.canalizaDebug` (sólo lectura: `S`, `activeCi`, `ciById`,
  `nodeById`, `findNode`) para poder inspeccionar el estado desde la consola
  del navegador sin exportar todo el proyecto — útil para depurar a futuro.

## 0.20.4 — circuitos también se completan en proyectos guardados, mismo color que en Circuitos, y color por circuito en cada caja

- Mismo patrón de bug que las cajas en la 0.20.3: si el proyecto guardado
  tenía `circuits: []` (de antes de existir `circuitos_para_canaliza`),
  quedaba así para siempre y bloqueaba "Tramo de caño" con *"Creá al menos
  un circuito antes de dibujar"*. `mergeCircuitosExtraidos()` ahora completa
  los circuitos faltantes en cada apertura, igual que ya se hacía con las
  cajas — sin pisar uno que el usuario ya haya editado acá.
- La paleta de colores de `circuitos_para_canaliza()` era propia y no
  coincidía con la de Circuitos. Ahora usa exactamente `COLORES` de
  `circuitos.html`, mismo índice por posición — mismo color en los dos
  módulos.
- Cada caja extraída ahora lleva `ringColor` con el color de su circuito
  (calculado igual que `colorDe()`), y el borde de la caja se pinta con ese
  color en vez del negro por defecto — un solo `if` aditivo en el dibujo del
  nodo, sin tocar nada más de Canaliza; si una caja no tiene circuito
  asignado, se ve como antes.
- Probado en navegador real reproduciendo ambos bugs juntos (circuitos vacíos
  + plano ok): confirmado que ya no aparece la alerta al trazar y que las
  cajas se ven con el color de su circuito.

## 0.20.3 — las cajas seguían sin aparecer si ya había un proyecto guardado, y ahora se ve el circuito de cada una sin hacer clic

- El self-heal de la 0.20.2 completaba plano y escala en un proyecto ya
  guardado, pero **no** las cajas — si ese guardado venía de antes de la
  0.20.1 (sin `nodes`), seguían sin aparecer. Ahora `mergeCajasExtraidas()`
  agrega, cada vez que se abre el módulo, las cajas ya extraídas que todavía
  no estén en el proyecto guardado (por id) — nunca pisa ni borra una que ya
  esté, así que lo que el usuario ya movió, editó o borró a propósito queda
  intacto. Se probó reproduciendo exactamente el caso (proyecto guardado con
  plano y circuitos ok pero 0 cajas) y confirmando en navegador real que las
  4 cajas de la obra de prueba aparecen solas.
- El circuito de cada caja ahora se ve directo en la etiqueta sobre el plano
  (ej. `A·IUG1`, `T1·TUG1`), no sólo al hacer clic — la nota interna
  (`Circuito: ...`) se mantiene además, para cuando se abre el panel de
  edición de la caja.

## 0.20.2 — el plano no se abría si ya había un proyecto de Canaliza guardado sin él

- **Causa**: el arranque de la 0.20.1 (plano/circuitos/cajas traídos solos)
  sólo corre la primera vez que se abre el módulo, cuando todavía no hay
  `canalizacion` guardada en la obra. Si en algún momento anterior se guardó
  un proyecto sin plano (por ejemplo, guardando antes de que este puente
  supiera pasarlo), esa foto vieja queda fija para siempre y tapa cualquier
  mejora posterior — el plano nunca vuelve a aparecer aunque la obra sí lo
  tenga.
- **Arreglo**: al cargar un proyecto ya guardado, si le falta el plano
  (`baseSrc`) o la escala (`pxPerM`) y la obra sí los tiene, se completan
  esos dos campos antes de importar. No se toca nada más del proyecto
  guardado — nodos, tramos y cableado ya hechos quedan intactos.
- Reproducido a propósito (un proyecto guardado con `baseSrc: null`) y
  confirmado en navegador real que ahora sí carga el plano y la escala.

## 0.20.1 — las cajas ya extraídas vuelven a aparecer solas en Canaliza

- **Corrección de fondo, quedó pendiente en el 0.20.0**: al pasar a guardar el
  proyecto tal cual lo produce `buildProjectData()` de Canaliza, se llevó
  puesta sin querer la traducción de elementos a `nodes` que sí existía en el
  0.19.1 (con el modelo de datos propio, ya descartado). Resultado: primera
  vez que se abría Canaliza para una obra, sólo llegaban el plano y los
  circuitos — las cajas (artefactos, tomas, llaves) ya extraídas y asignadas
  a un circuito en el resto de la app había que volver a marcarlas a mano.
- **`nodos_para_canaliza(obra)`** en `app/canalizacion.py`: traduce cada
  elemento ya extraído a un nodo de Canaliza (caja octogonal para artefactos,
  rectangular para tomas y llaves), en la posición real sobre el mismo
  `plano.png?zoom=2` que Canaliza usa de fondo (`posicionPdfPt * zoom`), con
  la letra ya asignada en el plano como etiqueta cuando existe, y una nota
  con el circuito al que ya pertenece (buscado por pertenencia en
  `circuito.elementos`, que es la fuente real — el campo `circuitoId` del
  elemento es legado, se conserva por la regla de no borrar claves pero no lo
  actualiza nada). Sólo se usa la primera vez que se abre el módulo, igual
  que `circuitos_para_canaliza()` — después manda el proyecto guardado.
- **`pxpermetro_para_canaliza(obra)`**: de paso, la escala que ya calibró el
  extractor (`plano.escala.ptPorMetro`) se manda convertida a `pxPerM`, así
  tampoco hace falta volver a calibrar a mano marcando dos puntos.
- `GET /api/obras/{id}/canalizacion` devuelve ahora también `nodos` y
  `pxPerM`. El puente en `canaliza.html` (el script chico, no el de Canaliza)
  los suma a lo que ya cargaba de circuitos y plano.
- Probado de punta a punta con un navegador real (Puppeteer): servidor real,
  obra de prueba con plano + 4 elementos + 2 circuitos, `canaliza.html`
  abierto tal cual lo abriría el usuario — las 4 cajas aparecen en su lugar
  exacto sobre el plano, con la escala ya calibrada (56.7 px/m) y sin haber
  tocado nada a mano.

## 0.20.0 — Canaliza integrada tal cual, no reimplementada

- **Cambio de estrategia, a pedido explícito**: el intento anterior
  reimplementaba la app de referencia y perdía todas sus funcionalidades
  (DRC, cableado de iluminación, PDF multi-hoja). Ahora se integra la app
  real (`canaliza.html`, ~2770 líneas) tal cual, con sólo tres agregados
  puntuales que se pidieron hacer en la otra conversación donde se armó:
  `window.canalizaExportar`/`window.canalizaImportar` expuestos desde el
  cierre del script, y una bandera para saltear el diálogo de autoguardado
  del navegador cuando corre integrada. El resto del archivo no se tocó.
- **`app/canalizacion.py` rehecho** de un modelo de datos propio (nodos,
  tramos) a algo mucho más simple: leer y guardar el proyecto tal cual lo
  produce la propia `buildProjectData()` de Canaliza, sin capa de traducción
  intermedia que mantener sincronizada.
- Los circuitos ya definidos en el módulo de Circuitos se traducen una sola
  vez al formato que espera Canaliza (`circuitos_para_canaliza()`) y viajan
  como punto de partida la primera vez que se abre el módulo — después, el
  proyecto guardado manda.
- Dos endpoints nuevos, reemplazando a los seis anteriores:
  `GET /api/obras/{id}/canalizacion` (proyecto guardado, o si es la primera
  vez, circuitos traducidos + URL del plano) y
  `POST /api/obras/{id}/canalizacion` (guarda el proyecto tal cual).
- Botón "Guardar en la obra" agregado a la barra de Canaliza, junto a los
  suyos propios de guardar/abrir como archivo — no reemplaza esos, se suma.
- Probado contra el servidor real: primera carga con circuitos traducidos
  correctamente (IUG→iluminación, TUG→tomas, con sección real), guardado y
  relectura del proyecto intactos.

## 0.19.1 — las cajas ya extraídas aparecen solas en canalización

- **Corrección de fondo**: las cajas octogonales y rectangulares ya se
  extraen del plano y se asignan a un circuito en el módulo de Circuitos —
  no tenía sentido pedir que se recrearan acá. Ahora aparecen solas (con
  línea punteada, del color de su circuito) apenas se abre canalización, y
  sirven directo como extremo de un tramo sin agregar nada.
- Sólo se agrega a mano lo que de verdad no viene de la extracción: el
  tablero, por dónde entra la acometida (medidor), la jabalina, y cajas de
  paso (octogonales o de inspección) para rutear entre cajas ya existentes.
- Un elemento extraído no se puede borrar desde este módulo (avisa y manda a
  Circuitos, que es donde corresponde editarlo).
- Se encontró y corrigió un bug propio de precedencia de operadores en el
  panel lateral: el aviso de "todavía no agregaste nada a mano" no se
  mostraba nunca, porque el `||` de reserva quedaba pegado a toda la
  concatenación en vez de sólo al resultado de la lista.
- Probado contra el servidor real: un elemento simulado como "ya extraído y
  asignado a un circuito" quedó disponible para trazar un tramo sin haber
  sido agregado manualmente.

## 0.19.0 — primera etapa de canalización

- **Nuevo módulo: Canalización** (`web/canaliza.html`, `app/canalizacion.py`).
  Primera etapa, apoyada en la app de referencia que se pasó como base
  (~2700 líneas) pero deliberadamente acotada: colocar cajas (tablero,
  octogonal, rectangular, medidor, jabalina, de inspección) sobre el mismo
  plano ya calibrado del resto de la app, y trazar tramos de caño —siempre
  ortogonales— entre dos cajas, asignados a un circuito ya existente. El
  diámetro de caño se sugiere solo, con la misma tabla de llenado real de la
  app de referencia (validada caso por caso: 3 conductores de 1,5mm² dan
  5/8", 6 dan 7/8", una mezcla de 2,5mm²+16mm² da 3/4").
  Borrar una caja borra en cascada los tramos que quedarían con una sola
  punta — probado contra el servidor real.
- **Pendiente, con honestidad**: el DRC completo (cruces de caños, cajas con
  más conductores de los que soportan, protecciones fuera de norma), el
  sistema de cableado de iluminación (retornos por conductor), el cálculo de
  longitudes reales, y la exportación a PDF con las hojas de cableado
  detallado y cómputo de materiales — son módulos grandes en sí mismos, y
  siguiendo la misma disciplina de todo este proyecto, se entregan probados
  en una próxima etapa en vez de apurados ahora.

## 0.18.1 — arreglado el recorte del PDF del tablero

- **Encontrado con el PDF real que mandaste, no con el texto extraído** (que
  se lee en cualquier orden y no muestra el problema real): el ancho de la
  hoja se calculaba con la cantidad nominal de bocas del tablero
  (`bocasPorPiso`), no con lo que hay de verdad colocado. Si un dispositivo
  quedaba más allá de ese ancho nominal —por ejemplo si el tablero se achicó
  después de ubicar térmicas—, la hoja lo recortaba justo en el borde.
- Ahora el ancho se calcula sobre el máximo real entre lo nominal y la
  posición + polos de cada dispositivo colocado. Reproducido el escenario
  exacto (bocasPorPiso=6 con una bornera en la posición 8) y confirmado con
  el render: antes se cortaba, ahora la hoja crece y se ve completa.

## 0.18.0 — el PDF del tablero rehecho con detalle real, y ajustes finos

- **El PDF del tablero, rehecho de fondo**: la entrega anterior lo simplificó
  demasiado (rectángulos lisos), justo lo contrario de lo pedido. Ahora usa
  el mismo lenguaje visual que el editor interactivo — tornillos con cruz o
  más, ventana con el nombre del circuito, teclas de la térmica, Δ y botón de
  test del diferencial, display del protector, terminales de la bornera — y
  el mismo ruteo de cables en escuadra con salto donde dos se cruzan (antes
  eran líneas rectas cruzándose sin ningún criterio).
- En el camino se encontró un bug de verdad: `insert_textbox` no dibuja nada
  si la caja es más angosta que el texto (fallaba en silencio), por eso las
  ventanas de las térmicas se veían vacías en el primer intento. Se cambió
  por un centrado manual con `insert_text` que siempre dibuja.
- **Marca de agua, otra vez ajustada**: 4,5% quedó casi invisible ahora que
  la opacidad se aplica de verdad (antes el bug del parámetro la dejaba
  siempre opaca, así que un número bajo no se notaba). 12% es un punto medio
  genuinamente visible. Además, en vez de "piso" o "techo" —que se rompían
  cada vez que cambiaba el default—, ahora se detecta si el valor guardado es
  uno de mis propios defaults de una entrega anterior (8, 14, 16, 4.5) y en
  ese caso se reemplaza por el vigente; un valor puesto a mano por el usuario
  se respeta tal cual.
- **Agregar ítem a la lista de precios, corregido**: si no había una
  categoría elegida en el filtro (que por defecto dice "Todas"), el ítem
  nuevo caía en "Otros" sin avisar — parecía que el botón no hacía nada.
  Ahora pregunta la categoría si hace falta, y confirma con un aviso.

## 0.17.0 — exportar el tablero a PDF, y el bug de fondo de la marca de agua

- **Exportar el tablero a PDF**, con dos páginas: una de conexionado a color
  con fondo claro (térmicas, peines, conectores y cables — estos últimos en
  línea recta, no en escuadra con saltos: es una versión simplificada del
  editor interactivo, no una réplica pixel a pixel), y otra de "tapa puesta"
  con sólo las térmicas y su etiqueta (circuito + corriente), pensada para
  imprimir y pegar como guía adentro del tablero real.
- **Encontrado el motivo real de que la marca de agua nunca se viera
  translúcida de verdad, en ninguna entrega anterior**: en esta versión de
  PyMuPDF, el parámetro `alpha=` de `insert_image()` no es opacidad — es sólo
  un flag de rendimiento sobre si la imagen tiene o no canal alfa propio.
  Nunca hizo nada. La única forma real de bajar la opacidad es armar un
  graphics state con `/ca` y aplicarlo a mano en el content stream, que es
  justo lo que hacía el PDF de referencia. Ahora se hace así, y quedó
  confirmado a ojo: antes se veía opaca a pesar del alpha bajo, ahora se ve
  genuinamente tenue.
- Marca de agua más grande (80% del ancho) y más translúcida (4,5%) que la
  referencia, a pedido explícito — con techo incondicional, para que ningún
  valor guardado de una entrega anterior la haga más visible de lo pedido.
- **Corregida la leyenda del pie del presupuesto**: tenía un salto de línea
  a mano justo en medio de la oración ("...por inflación u" / "otras..."),
  heredado sin querer del PDF de referencia. Ahora es un solo texto corrido
  que ajusta de línea donde corresponde por ancho, no a mitad de una idea.
- **La migración de precios ahora también corrige, no sólo agrega**: si un
  ítem ya existía pero con precio en $0 (de una semilla vieja, antes de
  cargar precios reales), se actualiza al precio de la semilla actual. Antes
  sólo se agregaban los que faltaban del todo, así que un ítem ya presente
  con $0 se veía igual de "no cargado" aunque el código ya lo tuviera resuelto.

## 0.16.0 — nodos alineados a los pines, formato de presupuesto fijo, tomas corregidas

- **Nodo y cable ahora coinciden exacto**: el nodo se dibujaba fuera del
  cuerpo de la térmica, y el cable conectaba al borde de la fila, no al
  tornillo real dibujado adentro del esquema. Los dos puntos quedaban a unos
  24px de distancia entre sí. Se unificó todo en una sola constante
  (`MARGEN_PIN`), verificado con Node: nodo y punto de conexión dan
  exactamente las mismas coordenadas.
- **La grilla ahora sí es submúltiplo de la distancia entre pines**: había un
  padding de ±2/4px en el ancho de cada térmica que rompía la alineación con
  la grilla. Se sacó ese padding (el margen visual entre térmicas se pasó
  adentro del propio dibujo SVG, sin tocar la posición de los tornillos) y
  ahora la distancia entre pines da exactamente 64px — múltiplo limpio de la
  grilla por defecto (8px).
- **Entradas de circuito intercaladas**: cada entrada de caño alterna su
  altura con la siguiente, simulando cómo entran los caños en la realidad
  (unos más adelante, otros más atrás) tal como en la foto de referencia.
- **Formato de presupuesto fijo**, leído directamente del PDF de referencia
  con PyMuPDF (no estimado a ojo desde una captura): marca de agua al 7% de
  opacidad, cuadrada, centrada exacta (antes estaba mucho más grande y más
  visible que lo pedido); logo de 46×46pt arriba a la derecha. Se agrupan los
  ítems por categoría (Puntos, Tomas, Iluminación, Tableros, Puesta a tierra)
  con tabla propia por categoría, subtotal y TOTAL GENERAL, igual que la
  referencia. Probado generando el mismo presupuesto de ejemplo: el total dio
  exactamente $2.709.156,00, idéntico al original.
- **Arreglado el motivo real de "faltan los tomas"**: `toma_heladera` y
  `toma_lavarropas` son subtipos que el extractor sí genera, pero
  `presupuesto.py` no los reconocía y cualquier toma de ese tipo caía
  silenciosamente en "Tomacorriente común" en vez de su categoría especial.

## 0.15.0 — el cableado se robaba los clics, y precios que se autocompletan

- **Arreglado: rutear un cable cerca de otro seleccionaba el otro** en vez de
  colocar el punto donde correspondía. La causa: el trazo invisible de 14px
  que agregué para poder seleccionar y borrar un cable quedaba clicable
  siempre, incluso mientras se estaba trazando uno nuevo. Ahora sólo
  intercepta el clic en modo "mover" (sin ninguna herramienta de cableado
  activa) — mientras se rutea, todo cable existente deja pasar el clic de
  largo.
- **Precios reales cargados en la semilla**, con los valores de la lista que
  se pasó: Punto de luz $19.363, Punto combinado $20.842, Tomacorriente común
  $24.525, las tres tomas especiales a $34.525, Boca combinada $24.525,
  artefactos a $29.715, los cuatro tableros, PAT $162.585, conexión al medidor
  $200.000, Flotante a 220V $100.000. "Flotante a 24V" quedó en $0 porque no
  se veía su valor en la imagen que se pasó — hay que cargarlo a mano.
- **Migración automática de la lista de precios**: la misma clase de problema
  que ya había aparecido con la marca de agua — un archivo ya guardado en
  disco de antes de agregar un ítem nuevo a la semilla nunca lo recibía solo.
  Ahora, al leer la lista, se completan automáticamente los ítems que falten
  respecto de la semilla actual, sin tocar ni reordenar los que ya estaban
  (incluidos los precios que se hubieran editado a mano). Probado: un archivo
  con sólo 3 ítems y un precio editado a mano (Punto de luz a $50.000) pasó a
  17 ítems, conservando ese $50.000 intacto y sin duplicar nada en una
  segunda lectura.

## 0.14.0 — conectores independientes, deshacer/rehacer, grilla, y arreglos

- **El conector vuelve a ser de un solo conductor**, no un par fase+neutro
  forzado: se elige la polaridad al activar la herramienta, y cada uno se
  coloca donde haga falta — uno de fase acá, uno de neutro allá, sin que
  tengan que ir pegados.
- **Deshacer / rehacer con atajos de teclado** (Ctrl+Z, Ctrl+Y o Ctrl+Shift+Z),
  con botones ↶↷ en la cabecera. Se encontró y corrigió un bug real de lógica
  antes de entregarlo: el historial guardaba el estado anterior al cambio en
  vez del nuevo, así que quedaba siempre un paso atrasado — el primer
  "deshacer" saltaba dos pasos de una, y el estado más reciente se perdía sin
  que "rehacer" pudiera traerlo de vuelta. Se corrigió y se verificó paso a
  paso con Node: 3 ediciones, deshacer x3, rehacer x3, cada valor exacto y sin
  saltos ni pérdidas; también se probó el recorte a 60 pasos de historial.
- **Ahora se puede borrar un tramo de cable ya conectado**: antes sólo los dos
  círculos de las puntas (3.5px) eran clicables, y si estaban pegados a una
  térmica quedaban tapados. Se agregó un trazo invisible de 14px a lo largo
  de todo el cable, así que cualquier parte visible se puede tocar para
  seleccionarlo y borrarlo con Delete.
- **Grilla configurable** para rutear cables (editable por tablero, 8px por
  defecto), con snap aplicado tanto al punto que se toca como a la vista
  previa en vivo.
- Las flechas ◀▶ para reordenar las bocas de caño ya funcionaban; se les puso
  un fondo circular porque el problema real era que no se notaban, perdidas
  entre el resto de los elementos.
- **Marca de agua, arreglada de fondo**: el problema real de la entrega
  anterior era que el valor de opacidad ya guardado en disco (8) nunca caía
  al nuevo valor por defecto, porque en Python `8 or 16` da 8, no 16. Ahora el
  piso de opacidad es incondicional (16% mínimo, sin importar lo guardado) y
  el tamaño subió a 86% del ancho de la hoja.

## 0.13.0 — ruteo vertical primero, conector con polaridad, marca de agua corregida

- **El cable ahora sale recto en vertical y recién al final dobla**, no al
  revés. Todo nodo de este tablero (un tramo de caño, el polo de un
  dispositivo, el propio conector) sale físicamente en vertical; salir
  doblando en horizontal justo al lado del nodo era lo que se sentía raro.
- **El conector entre pisos, mejorado de fondo**: antes era una sola línea
  gris sin polaridad, y crearlo exigía tocar un punto vacío exacto en la
  banda (impreciso). Ahora:
  - Lleva fase y neutro por separado, con sus propios nodos arriba y abajo,
    igual que un peine.
  - Es un extremo válido de cable: se puede cablear un peine a un conector,
    un conector a otro conector, siempre con la misma verificación de
    cortocircuito que todo lo demás.
  - Se puede anclar tocando un peine ya puesto (usa su centro exacto), en vez
    de sólo aceptar un click a ciegas en la banda vacía.
- **Marca de agua corregida**: se forzaba a un recuadro cuadrado, así que
  cualquier logo que no fuera 1:1 quedaba deformado. Ahora se lee la
  proporción real de la imagen y se respeta. También bastante más grande
  (74% del ancho de la hoja) y algo más visible por defecto (14% en vez de
  8%), pensado para logos con trazo fino como el que se probó.
- Validado con Node (el ruteo) y contra el servidor real (conector con
  polaridad, cortocircuito entre dos conectores, proporción del logo real
  preservada 2051×1576 → 1.30).

## 0.12.0 — ruteo en vivo, saltos de cruce, y arreglo del desconecte en los caños

- **Ruteo en vivo, como un diseñador de PCB**: desde el último punto puesto,
  el tramo en escuadra ahora sigue al mouse en tiempo real hasta el próximo
  click, en vez de recién mostrar el resultado una vez confirmado. Se
  actualiza en un overlay aparte, sin repintar todo el gabinete, para que
  sea fluido.
- **Arreglado el desconecte en los caños**: el tramo grueso (fase/neutro/
  tierra) y el cable fino que salía de ahí usaban dos cálculos de posición
  distintos que no coincidían — por eso el cable parecía nacer de la nada.
  Ahora comparten un único cálculo (`puntaDeStub`) y quedan pegados siempre.
- **Salto esquemático en los cruces**: cuando dos cables se cruzan en un
  punto (uno horizontal, otro vertical, de dos cables distintos), el más
  nuevo de los dos dibuja un saltito en arco por encima, como en un esquema
  eléctrico de mano. Sólo salta cruces puntuales — dos tramos paralelos
  superpuestos no generan ningún salto, porque ahí no hay forma de dibujarlo
  sin que deje de verse.
- Verificado con Node: dos cables perpendiculares generan exactamente un
  salto en el más nuevo y ninguno en el más viejo; dos tramos paralelos
  solapados no generan salto.

## 0.11.0 — caños sin límite fijo, cables ortogonales, Escape y Delete

- **Se saca el concepto de "N bocas fijas"**: ahora se van agregando entradas
  una por una (Acometida, Jabalina, o cualquier circuito ya creado), tantas
  como haga falta por el mismo lado — más de un circuito puede entrar por
  arriba o por abajo sin ningún tope artificial. Cada entrada se puede mover
  de izquierda a derecha con las flechitas ◀▶, y editarse o eliminarse
  tocándola de nuevo.
- **Cables siempre ortogonales**: ya no hay líneas inclinadas. Cualquier
  segmento entre dos puntos (el origen, un punto intermedio que se toque, o
  el destino) se dibuja en escuadra — horizontal y después vertical — tanto
  en el cable final como en la vista previa mientras se traza.
- **Escape vuelve a la herramienta Mover**, sea cual sea la que esté activa.
- **Seleccionar y borrar un cable con Delete**: tocar un cable ya no lo borra
  al toque — lo selecciona (se resalta punteado en cobre) y recién se quita
  al apretar Delete o Backspace. Escape también lo deselecciona.

## 0.10.1 — el cableado se tapaba con todo, no sólo con las térmicas

- **Encontrado el error real**: al poner el cableado "por detrás" en 0.10.0,
  quedó detrás del fondo decorativo del riel y de las bandas también (que no
  son térmicas, son sólo el dibujo de fondo) — por eso no se veía nada, no se
  podía clickear para editar, y los peines desaparecían. Ahora el orden es:
  primero el fondo decorativo, después el cableado (ya visible), y al final
  las térmicas — que son lo único que debe taparlo, y sólo donde están
  paradas.
- Esto también arregla la edición: antes el riel entero (todo su rectángulo)
  interceptaba el clic así estuviera vacío. Ahora sólo el cuerpo real de una
  térmica lo hace; en cualquier zona sin térmica, el clic llega al cable o al
  peine que está debajo.
- **Corregido el cable gris**: el color por polaridad se calculaba y se
  guardaba en el cable (fase/neutro/tierra) desde la entrega anterior, pero
  el dibujo nunca lo usaba — seguía con el color viejo. Ahora toma
  `cable.polaridad` directo.
- Verificado con Node armando un tablero completo (general, caño de
  acometida, un peine, un cable) y comprobando que el color, la posición de
  la térmica y el trazo del peine dan los valores esperados.

## 0.10.0 — polaridad, cortocircuito, y cableado siempre por detrás

- **Verificación de cortocircuito**: antes de crear cualquier cable se
  compara la polaridad de los dos extremos (fase, neutro o tierra) y se
  rechaza si no coinciden — "Eso conecta fase con neutro: es un
  cortocircuito." Aplica a caños, peines y nodos de dispositivo por igual.
- **Colores por polaridad en todos lados**: los nodos de cada polo se pintan
  marrón (fase), celeste (neutro) o verde (tierra) según la convención "el de
  la izquierda es fase". Ya no hay que adivinar cuál es cuál.
- **Tramos de cable en cada boca de caño**: al asignar una boca aparece un
  pedazo corto de cable por cada conductor que trae — marrón y celeste para
  acometida o un circuito común, más uno verde si el circuito es TUG o TUE
  (que necesitan tierra además de fase y neutro). La jabalina es un solo
  tramo verde. Cada tramo termina en su propio nodo: de ahí se cablea, no
  del caño en sí.
- **El cableado pasa siempre por detrás**: se pintan primero los cables,
  peines y conectores, y recién después los rieles y las térmicas — así una
  térmica nunca queda tapada por un cable. El cable se ve en los huecos entre
  pisos y en el canal lateral, y desaparece donde el gabinete lo tapa, como en
  una instalación real. Si se prefiere ver el recorrido completo siempre,
  conviene rutearlo a mano por el canal (con la herramienta de puntos
  intermedios) en vez de ir directo.
- Circuitos IUG/IUE/ACU/OCE siguen sin el conductor de tierra extra, tal como
  se pidió; si se quiere sumarlo también a ACU se puede extender igual que
  con TUG/TUE.

## 0.9.0 — nodos por polo, ruta libre, y selector de bocas por botones

- **Un nodo por polo, no uno por lado**: una térmica bipolar ahora tiene 2
  nodos arriba y 2 abajo (uno por polo), igual el diferencial y el protector.
  La bornera de tierra tiene sus terminales de costado, no arriba/abajo. Esto
  es lo que hacía falta para conectar en serie de verdad: el polo de fase
  puede ir a un lado y el de neutro a otro, sin que se estorben.
- **El peine ya no "tapa" el nodo**: como cada polo tiene su propio nodo, el
  punto donde el peine engancha una térmica sigue disponible para cablear
  otra cosa desde ahí mismo, sin nada especial que hacer.
- **Ruteo libre**: un cable ya no va siempre en línea recta por el canal
  lateral. Con la herramienta activa, después de tocar el primer extremo se
  pueden tocar tantos puntos intermedios como se quiera antes de tocar el
  segundo extremo, y el cable sigue exactamente esa ruta.
- **Selector de bocas de caño por botones**, no por texto: tocar una boca abre
  una lista con Acometida, Jabalina, y cada circuito ya creado, para elegir
  con un clic en vez de escribir el nombre.
- **Conector rediseñado** a partir de la foto de referencia: cuerpo con
  tornillo en cruz y lengüeta de contacto, en vez del rectángulo simple
  anterior.
- Validado de punta a punta: dos cables al mismo lado de una térmica pero a
  polos distintos (0 y 1) conviven sin problema; un polo fuera de rango se
  rechaza; una ruta con puntos intermedios se guarda y se puede reconstruir.

## 0.8.0 — bocas de caño fijas, y conexión en serie real

- **Bocas de caño en vez de posición libre**: como en la foto de referencia
  (los caños en corte que entran al gabinete), ahora son una cantidad fija
  —elegible, 1 a 12, por separado arriba y abajo— y se toca cada boca para
  decidir qué entra: acometida, un circuito puntual, o la jabalina. Tocar una
  boca ya asignada permite cambiarla sin duplicar el agujero.
- **Conexión en serie de verdad**: el problema de fondo era que sólo se podía
  cablear de un caño a una térmica directo. Ahora cada dispositivo tiene dos
  nodos (arriba y abajo, visibles con la herramienta "Cable / serie" activa) y
  un cable conecta *cualquier* combinación de caño, peine, o nodo de un
  dispositivo. Así se arma la cadena real: acometida → térmica general
  (que corta todo) → diferencial → peine → cada térmica del circuito.
  Un peine también puede ser el destino de un cable, para alimentarlo desde
  el diferencial en vez de asumir que siempre nace de la nada.
- Corregido un bug de origen propio encontrado en las pruebas: los ids se
  generaban con el milisegundo del reloj y podían repetirse si se creaban
  varios objetos en la misma corrida. Ahora usan un identificador realmente
  único.
- Validado de punta a punta contra el servidor real: boca fuera de rango,
  reasignar una boca sin romper los cables que ya dependían de ella (mismo id,
  se actualiza en el lugar), y la cadena completa caño → general → diferencial
  con sus tres tramos intactos.

## 0.7.0 — caños de entrada/salida y cableado por canal lateral

- **La etiqueta del circuito ahora se lee**: se movió adentro de la térmica, a
  la ventana donde normalmente iría la marca del fabricante, en negrita.
  Antes quedaba afuera del dibujo y se recortaba.
- **Protector corregido**: ya no mostraba una corriente en A como si fuera un
  amperímetro. Ahora tiene un display estilo 7 segmentos con la tensión de
  referencia ("220" + "V"), editable desde el panel de detalle.
- **Peine con fase y neutro diferenciados**: dos barras, marrón (fase, siempre
  la del polo izquierdo) y celeste (neutro), cada una con sus propios pines a
  la columna que corresponde. Un tripolar sin neutro sólo tiene barra de fase.
- **Sistema de caños**: una franja arriba de todo y otra abajo de todo del
  gabinete, donde se colocan los puntos de entrada/salida — acometida,
  cada circuito, la jabalina — con su símbolo de caño en corte.
- **Cable desde caño**: herramienta de dos clics que conecta un caño con la
  térmica (o la bornera, o la general) que corresponde.
- **El cable nunca cruza por encima de otra térmica**: viaja por un canal
  lateral reservado a la izquierda del gabinete hasta la altura del piso de
  destino, y recién ahí se mete hacia el dispositivo. No es literalmente "por
  detrás" del riel (en un esquema 2D de arriba, eso lo volvería invisible) —
  es la alternativa que mantiene el cable siempre visible y nunca superpuesto
  con ninguna térmica. Si preferís que directamente desaparezca detrás de los
  pisos intermedios, se puede ofrecer como variante en una próxima entrega.
- Probado de punta a punta contra el servidor real: caño, cable, borrado en
  cascada del caño con su cable, y rechazo de tipo de caño inválido.

## 0.6.0 — conexionado con peines y conectores

- **Mucho más alto en Y**, como se pidió: cada piso pasa de 108px a un riel de
  150px, más dos bandas de cableado de 78px arriba y abajo (llegada y salida).
- **El peine deja de ser un simple interruptor visual** y pasa a ser un objeto
  real: herramienta "Peine" → tocás la primera térmica del tramo, tocás la
  última, y el peine las une en paralelo. Se dibuja en la banda superior, con
  pines bajando a cada térmica alcanzada, tal como en la foto de referencia.
- **Conector entre pisos**, la pieza de la foto: herramienta "Conector al piso
  siguiente" → tocás la banda de salida de un piso, tocás la banda de llegada
  del piso de abajo, y se dibuja el puente que baja el bus. Sólo se permite al
  piso inmediatamente siguiente, como corresponde físicamente.
- Tocar un peine o un conector ya puesto permite borrarlo (con confirmación).
- Validado con Node: la geometría dio las coordenadas esperadas (el peine
  queda en la banda superior con pines hasta el riel; el puente recorre
  exactamente la altura de un piso completo, de banda inferior a banda
  superior del siguiente) y las llamadas reales a la API crean, rechazan y
  validan peines y conectores como corresponde.
- Se retira el selector "peine / individual" por riel de la versión anterior:
  quedó reemplazado por este sistema.

## 0.5.2 — causa real del bug de las térmicas, y esquemas nuevos

- **Encontrada la causa de fondo** de que las térmicas de los circuitos no
  aparecieran: los circuitos armados antes de crear el tablero quedan con
  `tableroId` vacío, y sincronizar sólo buscaba circuitos ya vinculados. Ahora,
  si la obra tiene un único tablero (el caso normal), sincronizar **reclama**
  los circuitos sueltos automáticamente y les asigna ese tablero. Probado de
  punta a punta contra el servidor.
- **Corrección de bocas**: quedó bien esta vez — 12 bocas por piso, una
  térmica bipolar ocupa 2.
- Dibujo esquemático rehecho a partir de las cinco referencias: térmica con
  tornillos en cruz arriba y en más abajo, diferencial con botón T de test y
  ventana indicadora, protector con display y botonera, bornera con tornillos
  en tres grupos, riel DIN con las ranuras típicas de fondo en cada piso. Sin
  ninguna marca de fábrica — sólo contorno, la corriente ("C16", "40A/30mA") y
  el circuito.
- Validado el SVG generado con Node antes de entregar (no sólo mirado a ojo).

## 0.5.1 — correcciones del tablero

- **Corrección de concepto**: una boca es el ancho de una llave monopolar (no
  usada, prohibida). Una térmica bipolar ocupa 2 bocas. Un riel de 12 bocas
  entran 6 térmicas — no 6 bocas como estaba antes. Los presets pasan a 12,
  24, 36, 48 y 72 bocas, todos con 12 bocas por piso.
- **Nada se coloca solo.** La térmica general, el diferencial, la bornera de
  tierra y las térmicas de cada circuito nacen en una **bandeja**, afuera del
  gabinete. El usuario los arrastra al riel. Esto también corrige el aporte de
  que las térmicas de circuitos creados antes "no aparecían": ahora siempre
  están visibles en la bandeja hasta que se colocan, en vez de quedar
  invisibles si no encontraban lugar solas.
- **Dibujo esquemático** de cada dispositivo (contorno, llaves, sin marca de
  ninguna fábrica): térmica con "C" + corriente, diferencial con Δ y botón de
  test, bornera con símbolo de tierra, protector con indicador. Debajo de cada
  térmica de circuito, su nombre.
- Tablero más grande (bocas de 64px, antes 42) y con más aire.
- **Entrada arriba/abajo** ahora es una flecha visible sobre o bajo cada
  dispositivo colocado, más un selector explícito en el panel de detalle al
  tocar un dispositivo (antes sólo existía como ícono chico, poco visible).
- **Cableado — primera versión**: cada riel elige "peine" o "conectores
  individuales" y se dibuja en consecuencia (una barra continua o tramos
  cortos entre térmicas vecinas). Pendiente para una próxima entrega: el
  conexionado punto a punto con la canalización real del plano.
- Agregar dispositivos sueltos (térmica, diferencial, bornera, protector) con
  un clic, y quitarlos del tablero con confirmación.

## 0.5.0 — tablero, y arreglo de fondo en circuitos

- **Lista de precios** actualizada a las categorías reales: Puntos, Tomas,
  Iluminación, Tableros, Puesta a tierra, Trabajos adicionales (aparte) y
  Automatizaciones (aparte). Orden manual por categoría con flechas, como en
  la app anterior.
- **Arreglo de fondo en circuitos**: la familia de un elemento ya no depende
  sólo de si es artefacto o toma — se afina por subtipo. Antes una
  preinstalación de A.A. (que para el extractor también es "toma") podía
  colarse en un TUG al sombrear una zona, sin ningún aviso. Ahora las familias
  son `luz`, `tomas_general`, `tomas_especial`, `tomas_aa` y `tomas_otro`, y
  mezclar familias en un circuito es **error**, no advertencia.
- **Modo Individual** en circuitos: un clic agrega o saca un elemento del
  circuito activo al toque, sin pasar por el lote. El modo Zona sigue para
  sombrear rangos.
- **Deshacer / rehacer** en circuitos (Ctrl+Z / Ctrl+Y), sobre altas, bajas y
  movimientos entre circuitos.
- **Módulo de tablero** (`web/tablero.html`): presets de gabinete (8 a 36
  bocas) o a medida, con distribución automática en pisos; general y
  diferencial por defecto (25 A / 40 A, editables), bornera de tierra de riel
  DIN, protector de sobretensión opcional del tamaño de una térmica.
  Una térmica por circuito, dimensionada según su protección y la cantidad de
  polos que corresponde (mono 2P, trifásico 3P o 4P según corte neutro).
  Distribución arrastrando con el mouse sobre el riel, con validación de
  superposición y de espacio excedido en tiempo real.
- Los circuitos ahora se asignan a un tablero (`circuitos.tableroId`), y desde
  ahí "Sincronizar circuitos" agrega o quita térmicas automáticamente.
- **Pendiente para una próxima entrega**: el conexionado gráfico completo
  (peine, conectores, guirnaldas, entrada de caños arriba/abajo dibujada) —
  por ahora cada dispositivo guarda de qué lado se alimenta, pero el dibujo
  del cableado en sí todavía no está.

## 0.4.0 — precios y presupuesto

- Lista de precios global (`web/precios.html`), editable por categoría, con
  ajuste porcentual masivo.
- Al presupuestar, los precios se **congelan dentro de la obra**: actualizar la
  lista después no mueve un presupuesto ya armado. Si algún ítem congelado
  cambió de precio en la lista vigente, se muestra la variación para decidir
  si conviene reajustar.
- Módulo de presupuesto (`web/presupuesto.html`): cantidades sugeridas desde
  los elementos del plano, extras y adicionales, ítems marcables como
  opcionales (se muestran aparte y no suman al total), descuento por
  porcentaje o por monto fijo, y precio final para redondear (queda registrado
  como "ajuste").
- Logo y marca de agua configurables desde Configuración, con vista previa.
  La marca de agua se puede regular en opacidad.
- Generador de PDF del presupuesto (PyMuPDF, sin dependencias nuevas): logo,
  datos de la empresa, tabla de trabajos, extras, opcionales y totales.
- Se agrega `VERSIONING.md`: versión `0.MINOR.PATCH` hasta que el ciclo
  completo (extraer, circuitos, canalización, presupuesto, seguimiento)
  funcione de punta a punta, momento en que pasa a `1.0.0` con semver estricto.
  La versión ahora se muestra en la cabecera del tablero.

## 0.3.1

- El armado de circuitos pasa a hacerse sobre el plano: se sombrea una zona con
  el mouse y quedan marcados los elementos que correspondan al tipo de circuito
  activo (iluminación o tomas). Shift suma a lo ya marcado.
- Cada circuito muestra su color en el plano, y los elementos sin asignar quedan
  en gris.
- Valores por defecto por tipo: IUG 1,5 mm² / 10 A, TUG y TUE 2,5 mm² / 16 A,
  ACU 2,5 mm² / 20 A.
- Aviso nuevo cuando un circuito mezcla familias (una tecla dentro de un TUG).
- Las obras sin plano siguen usando la lista.

## 0.3.0 — circuitos

- Módulo de circuitos: agrupar elementos en IUG, TUG, IUE, TUE, ACU y OCE,
  con sección y protección por circuito.
- Chequeos: elementos sin circuito, elementos en dos circuitos, circuito vacío,
  máximo de bocas por tipo, sección mínima y protección contra sección.
- Obras sin plano, para reparaciones y trabajos chicos: los elementos se cargan
  a mano desde circuitos.
- Corrige la leyenda "alimentación / extractor", que se partía en dos y hacía
  saltar un falso aviso de caja faltante.

## 0.2.1

- Corrige el desfase de los elementos en planos apaisados: el visor fijaba el
  sistema de coordenadas antes de conocer el tamaño real de la hoja.
- Los vínculos entre artefactos y teclas pasan a un módulo único (`vinculos.py`)
  y se recalculan en vivo: al colocar una caja a mano, los avisos de "letra sin
  artefacto" y "tecla sin artefacto" desaparecen solos.
- Al colocar un artefacto o una tecla a mano se pide la letra.
- "Agregar caja" permite elegir el tipo.

## 0.2.0 — FY-App

- La app pasa a llamarse FY-App; los datos guardados con el nombre anterior se
  mudan solos al arrancar.
- Se quita la detección automática de ambientes: era poco confiable y el
  agrupamiento lo hace el usuario en el módulo de circuitos. Sale OpenCV como
  dependencia.
- Las leyendas sin caja dibujada pasan a ser error `caja_faltante`, con botón
  para colocar la caja en el plano.
- Calibración manual de escala marcando dos puntos e ingresando la medida.
- El extractor corre solo al abrir el revisor por primera vez.
- "Fuerza" pasa a llamarse "Otros".

## 0.1.0 — esqueleto y extractor

- Servidor local en Python con interfaz HTML, sin dependencias para el núcleo.
- Contrato `obra.json` v1: bloques por módulo, ids estables, regla de no borrar
  claves desconocidas.
- Tablero con resumen por obra, filtros y la vía de progreso.
- Sincronización con repositorio privado de GitHub, una carpeta por obra.
- Verificación de acceso escribiendo un archivo de prueba.
- Carga del plano en PDF, guardado como archivo aparte.
- Extractor: escala, punto de referencia, artefactos, tomas, teclas,
  circuitos y combinados.
- Revisor visual con corrección manual y marca de revisado.
