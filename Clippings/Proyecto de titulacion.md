**CENTRO DE ENSEÑANZA TÉCNICA INDUSTRIAL**

Organismo Público Descentralizado Federal

**REPORTE DE PROYECTO O PROTOTIPO DE APLICACIÓN DEL CONOCIMIENTO**

Protocolo de proyecto de titulación

**PROTOTIPO MECATRÓNICO PARA EL ENDEREZADO AUTOMÁTICO DE ROTORES DE FRENO DE DISCO PARA BICICLETA MEDIANTE MEDICIÓN LÁSER Y DEFORMACIÓN PLÁSTICA CONTROLADA**

Presenta:

**Gerardo Monárrez Gallegos**

Matrícula 23110200

**Ingeniería Mecatrónica**

Zapopan, Jalisco

Septiembre de 2026

  

# **Resumen**

Con la creciente popularidad del uso de la bicicleta en estos tiempos, surge una problemática que afecta a todo aquel que en su bicicleta cuente con frenos de disco. Frecuentemente podemos encontrar que la mayoría de los rotores en las bicicletas usadas en el día a día no están completamente planos. Esto causa una pérdida de rendimiento al pedalear, un desgaste no uniforme de balatas y rotores y, en varios casos, ruidos durante la marcha. Ya existe herramienta con la cual se puede intentar enderezar los rotores; sin embargo, la eficiencia de dichas herramientas varía entre técnicos, ya que depende de una referencia visual y de una técnica de enderezado que no provee ninguna retroalimentación cuantitativa directa (Park Tool, 2025).

Con dicha problemática presente, este trabajo presenta el diseño e implementación de un prototipo para el enderezado automático de rotores de freno de disco fabricados en acero inoxidable para bicicletas. El sistema integra un sensor de desplazamiento láser por triangulación para medir la deformación lateral (runout) con resolución micrométrica, un eje motorizado con adaptador intercambiable de seis tornillos y Center Lock para rotar el rotor, y un mecanismo de deformación localizada basado en un actuador lineal eléctrico de 3 kN que aplica una corrección plástica controlada. Se desarrolla un modelo elastoplástico simplificado que considera el límite de fluencia y la recuperación elástica del acero para estimar la sobrecurvatura necesaria en cada punto crítico. En el prototipo se busca implementar un flujo de trabajo en lazo cerrado de medición y corrección, y establecer una base para optimizar la repetibilidad del proceso de reacondicionado de rotores de bicicleta a pequeña escala.

El alcance del trabajo es el de un prototipo de laboratorio orientado a la validación del principio de funcionamiento y del modelo de corrección, no el de un producto terminado para comercialización.

_Palabras clave: triangulación láser, deformación lateral, runout, recuperación elástica, deformación elastoplástica, mecatrónica, enderezado automático._

# **Abstract**

This work presents the design and implementation of a mechatronic prototype for the automated straightening of single-material stainless-steel bicycle disc brake rotors. The system integrates a laser triangulation displacement sensor to measure lateral runout with micrometer resolution, a motorized spindle with an interchangeable six-bolt and Center Lock adapter to rotate the rotor, and a localized deformation mechanism driven by a 3 kN electric linear actuator that applies controlled plastic correction. A simplified elastoplastic model considering the steel's yield strength and springback is developed to estimate the required over-bend at each critical point. The prototype implements a closed-loop measurement-correction workflow and establishes a basis for optimizing process repeatability in small-scale rotor reconditioning. The scope of this work is a laboratory prototype intended to validate the operating principle and the correction model, not a finished commercial product.

_Keywords: laser triangulation, lateral runout, springback, elastoplastic deformation, mechatronics, automated straightening._

  

# **1. Planteamiento del problema**

Los rotores de frenos de disco en bicicletas frecuentemente presentan deformaciones laterales debido a impactos, calor y manejo. Estos defectos generan rozamiento con las pastillas, causando ruido, desgaste irregular, reducción del rendimiento de frenado y pérdida de velocidad notable por arrastre parásito. La desviación lateral recomendada se ubica por debajo de aproximadamente 0.3 mm a 0.5 mm para un funcionamiento aceptable en la mayoría de los sistemas; sin embargo, sistemas de alta gama con separaciones pastilla-rotor más estrechas manejan tolerancias aún más cerradas.

El problema se agrava porque el rotor es una pieza delgada: los espesores nominales comerciales van de 1.5 mm a 2.0 mm, y los fabricantes marcan espesores mínimos de servicio muy próximos al nominal —1.5 mm en Shimano, 1.52 mm en Hayes y 1.55 mm en SRAM (Feedback Sports, 2019)—. Esto significa que cualquier corrección que remueva material, como el rectificado empleado en la industria automotriz, es inviable en bicicleta: la ventana entre el espesor nominal y el de descarte es de apenas unas décimas de milímetro. La única vía técnicamente válida es la corrección geométrica por deformación plástica, sin remoción de material.

Actualmente, el proceso de enderezado se realiza de forma manual con indicadores de carátula y herramientas de mano tipo horquilla. El procedimiento documentado por el propio fabricante de la herramienta establece como criterio de aceptación que la desviación sea visualmente "menor que el grosor de una tarjeta de presentación" (Park Tool, 2025), es decir, un criterio cualitativo y no una medición. Esto introduce variabilidad dependiente del operador, no genera registro del estado inicial ni final de la pieza, y carece por completo de retroalimentación cuantitativa sobre la magnitud de la deformación aplicada: el técnico dobla, observa y repite hasta que el defecto deja de ser visible.

No existe, dentro del contexto de talleres pequeños y servicio postventa, una solución compacta y de bajo costo que integre un sistema de enderezado mediante medición de alta resolución, deformación controlada y retroalimentada. Los sistemas que sí ofrecen esa capacidad de medición pertenecen al ámbito automotriz e industrial, tienen un costo de uno a dos órdenes de magnitud superior, y únicamente miden: no corrigen.

# **2. Justificación**

La solución planteada es técnicamente viable y socialmente relevante, ya que reduce el desperdicio de componentes, mejora la seguridad y la calidad del frenado, y ofrece a talleres y marcas una herramienta para estandarizar el servicio. La información generada al escanear los rotores habilita decisiones basadas en datos: aceptar, reprocesar o descartar un rotor; ajustar los parámetros de doblado; y cuantificar la repetibilidad del proceso.

A continuación se desglosa la justificación en sus tres dimensiones —relevancia, pertinencia y factibilidad— conforme a los lineamientos de titulación vigentes (CETI, 2022).

## **2.1 Relevancia**

El impacto del proyecto se distribuye en tres niveles de beneficiarios claramente identificables.

Para el usuario final, un rotor con deformación lateral produce arrastre continuo de la pastilla, lo que se traduce en pérdida de energía mecánica en cada pedalada, ruido constante y desgaste acelerado tanto de la pastilla como de la pista de frenado. Corregir la geometría restaura el rendimiento sin ningún costo de reemplazo.

Para el taller, el proyecto convierte una tarea artesanal, no facturable con precisión y dependiente de la experiencia individual del técnico, en un procedimiento con tiempo acotado, resultado medible y evidencia documental. Un mapa de deformación antes y después es un entregable que el cliente puede verificar, lo que permite cobrar el servicio como una operación técnica y no como un ajuste informal.

En el plano ambiental y económico, cada rotor recuperado es un componente de acero inoxidable que no se envía a residuo y que no se reemplaza. Considerando que un rotor comercial se descarta frecuentemente por deformación y no por desgaste de la pista —es decir, conservando aún espesor útil por encima del mínimo de servicio—, la extensión de vida útil es directa y cuantificable en términos de masa de acero y de costo evitado para el usuario.

Finalmente, los datos que genera el sistema tienen valor en sí mismos: al registrar el perfil angular de cada rotor procesado se construye un histórico que permite discriminar entre deformación recuperable y daño estructural, y establecer criterios objetivos de descarte que hoy no existen en el nicho de la bicicleta.

## **2.2 Pertinencia**

La pertinencia del proyecto se sostiene sobre tres hechos verificables: la tecnología de medición está madura, las propiedades del material están documentadas, y la brecha de aplicación está vacía.

En cuanto a la medición, la metrología láser de desplazamiento por triangulación es una técnica consolidada y de uso industrial rutinario en la caracterización de discos y ejes rotatorios. Sistemas comerciales dedicados específicamente a disco de freno automotriz, como el capaNCDT DTV de Micro-Epsilon, determinan la variación de espesor y la excentricidad sobre toda la circunferencia del disco mientras este gira, con anchos de banda dinámicos que alcanzan los 20 kHz (Micro-Epsilon, s.f.). La transferencia de este principio a un rotor de bicicleta no requiere desarrollo tecnológico nuevo, únicamente adaptación de escala y de costo.

En cuanto al material, los rotores comerciales se fabrican predominantemente en aceros inoxidables martensíticos de la serie 400, típicamente AISI 410 y AISI 420. Sus propiedades mecánicas están ampliamente documentadas: módulo de Young E ≈ 190 GPa, coeficiente de Poisson ν = 0.28, y límite de fluencia en el intervalo de 290 MPa a 580 MPa para el AISI 410 según su condición de tratamiento (MakeItFrom, 2020). Esta caracterización permite construir un modelo predictivo de recuperación elástica con parámetros conocidos y definir ventanas de operación seguras que no comprometan el espesor mínimo del rotor.

En cuanto a la brecha de aplicación, la revisión del estado del arte presentada en la sección 5.1 muestra que los sistemas automatizados existentes se dividen en dos familias sin intersección: los que miden con precisión pero no corrigen —bancos de metrología automotriz—, y los que corrigen pero removiendo material —tornos y rectificadoras de disco—. En el nicho específico de la bicicleta, la corrección se realiza exclusivamente a mano. El proyecto ocupa un espacio que hoy no está cubierto por ningún producto ni por ninguna publicación identificada.

## **2.3 Factibilidad**

El estudio de viabilidad se articula en los tres puntos que establece la guía de estilo: la oportunidad y el control de costos, el conocimiento de los límites y capacidades del proyecto, y la hoja de ruta para alcanzar la meta planteada (CETI, 2022).

### **2.3.1 Oportunidad y nicho de aplicación**

La oportunidad se define por la relación entre el costo del equipo y el del consumible que sustituye. Un rotor de gama media tiene un precio de reposición en el mercado nacional que hace que el reacondicionamiento sea económicamente atractivo a partir de un volumen modesto de piezas procesadas. El prototipo se construye con componentes de catálogo disponibles en el mercado local y en plataformas de importación directa, lo que mantiene la inversión inicial dentro del rango accesible para un proyecto académico y, eventualmente, para un taller independiente.

El nicho es concreto: talleres de servicio de bicicleta, flotillas de renta y de movilidad compartida, y áreas de servicio postventa de marcas distribuidoras. En todos estos casos el volumen de rotores deformados es recurrente y el reemplazo representa un costo directo.

### **2.3.2 Límites, capacidades y factores de riesgo**

Se dispone de acceso a los recursos materiales y de infraestructura necesarios: equipo de soldadura y corte para la fabricación de la estructura en PTR, herramienta de banco para ensamble y ajuste, e instrumentación básica de laboratorio para la verificación independiente de las mediciones del sensor mediante comparador de carátula patrón.

Los factores que pueden afectar negativamente al proyecto, y las acciones previstas para cada uno, se resumen en la Tabla 1.

**Tabla 1**

_Factores de riesgo del proyecto y acciones de mitigación previstas._

|**Factor de riesgo**|**Efecto sobre el proyecto**|**Acción de mitigación**|
|---|---|---|
|Variabilidad del límite de fluencia entre marcas de rotor|El modelo de sobrecurvatura subestima o sobreestima la corrección|Ganancia adaptativa: el algoritmo ajusta el factor de sobrecurvatura con el residual medido tras la primera iteración de cada pieza|
|Flexibilidad de la estructura de montaje bajo carga|La carrera del actuador no se transmite íntegra al rotor y la corrección resulta menor a la calculada|Estructura en PTR soldada con triangulación en el plano de carga; medición de la deflexión real con el propio sensor láser, no con la posición comandada|
|Ruido y vibración durante el giro del rotor|Contaminación del perfil angular medido|Giro a baja velocidad, promediado de múltiples vueltas y filtrado del perfil por descomposición armónica|
|Resolución insuficiente en la cadena de adquisición analógica|El sistema no distingue variaciones por debajo de la tolerancia objetivo|Conversión analógico-digital de 16 bits sobre el lazo de 4-20 mA en lugar de la entrada de 12 bits del microcontrolador|
|Daño irreversible al rotor por sobrecorrección|Pérdida de la pieza de prueba y riesgo de seguridad|Límite de carrera por software y tope mecánico; interrupción del ciclo si el residual no mejora en dos iteraciones consecutivas|
|Rotores con daño estructural previo (fisuras, sobrecalentamiento)|El rotor no admite corrección y puede fracturar|Criterio de exclusión documentado e inspección visual y de espesor previa a cada ensayo|

Como factores positivos, el proyecto se apoya en un conjunto de subsistemas que se pueden validar de forma independiente antes de la integración, lo que reduce el riesgo de que una falla tardía comprometa el calendario completo. Adicionalmente, el modelo teórico de recuperación elástica admite verificación experimental directa sobre probetas planas del mismo espesor, sin necesidad de sacrificar rotores durante la etapa de caracterización.

### **2.3.3 Dimensionamiento del actuador: verificación de factibilidad técnica**

El dimensionamiento del actuador constituye el punto crítico de factibilidad técnica, ya que determina la selección del componente de mayor costo y la rigidez exigida a la estructura. Se estima mediante el modelo de flexión en tres puntos aplicado a la sección rectangular del rotor.

La sección transversal del rotor bajo el punto de contacto se modela como un rectángulo de ancho efectivo b y espesor t. Para esta geometría, el momento de inicio de fluencia y el momento plástico total valen, respectivamente:

**My = σ****y** **· (b · t²) / 6          Mp = σ****y** **· (b · t²) / 4**

En una flexión en tres puntos con claro entre apoyos L y carga central F, el momento flexionante máximo es Mmáx = F · L / 4. Despejando la fuerza necesaria para alcanzar cada condición:

**Fy = 2 · σy · b · t² / (3 · L)          Fp = σy · b · t² / L**

Caso nominal. Tomando un acero AISI 410 en condición recocida con σy = 400 N/mm², un ancho efectivo de contacto b = 8 mm, un espesor t = 1.8 mm y un claro entre apoyos L = 30 mm:

**Fy = 2 · (400 N/mm²) · (8 mm) · (1.8 mm)² / (3 · 30 mm) = 20 736 N·mm² / 90 mm² = 230.4 N**

**Fp = (400 N/mm²) · (8 mm) · (1.8 mm)² / (30 mm) = 10 368 N·mm² / 30 mm² = 345.6 N**

Caso conservador. Para un rotor de acero martensítico en condición templada, con σy = 1 000 N/mm², una zapata de contacto ancha b = 20 mm, espesor máximo t = 2.0 mm y un claro reducido L = 20 mm:

**Fp = (1 000 N/mm²) · (20 mm) · (2.0 mm)² / (20 mm) = 80 000 N·mm² / 20 mm² = 4 000 N**

El intervalo de fuerza requerida abarca por tanto desde aproximadamente 230 N en el caso nominal hasta 4 000 N en el escenario más desfavorable. Un actuador lineal eléctrico de 3 kN cubre con amplio margen el caso nominal y la mayor parte del intervalo intermedio, y sitúa el escenario extremo fuera del rango de operación. Esta condición se gestiona por diseño y no por sobredimensionamiento: el ancho efectivo de la zapata b y el claro entre apoyos L son parámetros geométricos bajo control del diseñador. Reduciendo la zapata a b = 8 mm y ampliando el claro a L = 30 mm en el mismo escenario templado, la fuerza plástica requerida cae a 1 067 N, holgadamente dentro de la capacidad del actuador seleccionado.

La carrera útil requerida es reducida. Las deformaciones a corregir son del orden de 0.3 mm a 1.0 mm, y la sobrecarrera necesaria para vencer la recuperación elástica se estima en la sección 5.3 en un factor de tres a cinco veces la corrección permanente buscada. Una carrera de 10 mm a 20 mm resulta suficiente, lo que justifica la elección de un actuador de recorrido corto, más rígido y más económico que uno de carrera larga.

### **2.3.4 Hoja de ruta**

La hoja de ruta del proyecto se organiza en seis etapas secuenciales con validación intermedia, de modo que cada subsistema se verifica de forma aislada antes de integrarse. Las etapas son: fundamentación teórica y definición de requisitos; diseño mecánico y selección de componentes; fabricación de la estructura y de los adaptadores de montaje; integración electrónica y desarrollo del firmware de adquisición; implementación del modelo de corrección y del algoritmo iterativo; y finalmente validación experimental y redacción del reporte. El detalle temporal se presenta en la sección de cronograma y el desglose económico en la sección de costos.

## **2.4 Costos**

El presupuesto se estructura como una lista de materiales de prototipo único, con precios en pesos mexicanos expresados como intervalo, dado que varios componentes se adquieren por importación directa y su costo depende del tipo de cambio y del régimen de envío vigente al momento de la compra. La Tabla 2 presenta el desglose.

**Tabla 2**

_Lista de materiales y presupuesto estimado del prototipo, en pesos mexicanos._

|**Concepto**|**Cant.**|**Costo unitario (MXN)**|**Subtotal (MXN)**|
|---|---|---|---|
|Sensor de desplazamiento láser CMOS serie FSD22, salida 4-20 mA / 0-5 V|1|2 000 – 5 000|2 000 – 5 000|
|Actuador lineal eléctrico 3 kN, recorrido corto|1|2 000 – 3 000|2 000 – 3 000|
|Motor paso a paso Cloudray Nema 23 con codificador, 3.0 N·m|1|1 000 – 3 000|1 000 – 3 000|
|Driver de lazo cerrado para Nema 23 y fuente conmutada 24 V / 350 W|1|1 500 – 2 200|1 500 – 2 200|
|Perfil PTR, placa, consumibles de soldadura y pintura|—|3 000|3 000|
|Mandril y adaptadores intercambiables Center Lock / 6 tornillos (maquinado)|1|1 200 – 1 800|1 200 – 1 800|
|Rodamientos, guía lineal, tornillería y elementos de fijación|—|900 – 1 400|900 – 1 400|
|Microcontrolador, convertidor A/D de 16 bits, celda de carga y acondicionamiento|1|1 100 – 1 700|1 100 – 1 700|
|Gabinete, cableado, conectores y elementos de seguridad|—|700 – 1 000|700 – 1 000|
|**Total estimado**|||**13 400 – 21 100**|

El punto medio del intervalo se sitúa alrededor de 17 000 MXN. Los tres componentes de instrumentación y actuación —sensor, actuador y motor— concentran aproximadamente el 55 % del presupuesto, mientras que la estructura mecánica representa cerca del 18 %. Esta distribución es coherente con la naturaleza del proyecto: el valor está en la cadena de medición y control, no en la estructura, que se fabrica internamente en PTR soldado precisamente para contener el costo.

No se contemplan costos de mano de obra, dado que la fabricación, el ensamble y la programación los realiza el propio sustentante como parte del trabajo de titulación. Tampoco se incluye el costo de los rotores de prueba, que se obtienen de piezas de descarte de talleres locales sin costo de adquisición.

## **2.5 Cronograma**

El desarrollo se planifica en un horizonte de nueve meses, de agosto de 2026 a abril de 2027, con dos hitos de entrega: el protocolo de titulación y su presentación en coloquio en diciembre de 2026, y la entrega del reporte final en abril de 2027. La Tabla 3 presenta la distribución de actividades.

**Tabla 3**

_Cronograma general de actividades del proyecto._

|**Etapa**|**Actividad**|**Periodo**|
|---|---|---|
|1|Investigación documental, estado del arte y definición de requisitos|Ago – Oct 2026|
|2|Diseño mecánico, cálculo de dimensionamiento y selección de componentes|Oct – Nov 2026|
|3|Fabricación de la estructura en PTR y de los adaptadores de montaje|Nov 2026 – Ene 2027|
|4|Integración electrónica y firmware de adquisición del perfil angular|Ene – Feb 2027|
|5|Caracterización experimental del material e implementación del algoritmo de corrección|Feb – Mar 2027|
|6|Pruebas de validación, análisis de resultados y redacción final|Mar – Abr 2027|

Las etapas 2 y 3 se traslapan parcialmente con el periodo de entrega del protocolo, lo que permite que la adquisición de componentes de importación —el elemento con mayor incertidumbre de tiempo de entrega— inicie con suficiente anticipación respecto a la etapa de integración.

# **3. Objetivos**

## **3.1 Objetivo general**

Diseñar e implementar un prototipo mecatrónico que mida y enderece rotores de freno de disco de bicicleta mediante un lazo cerrado de medición láser y deformación plástica controlada.

## **3.2 Objetivos específicos**

1.    Generar perfiles de desplazamiento lateral de los rotores, con resolución menor a 0.05 mm, mediante un sensor de triangulación láser sincronizado con la posición angular del eje motorizado.

2.    Desarrollar un modelo elastoplástico simplificado que estime la sobrecurvatura necesaria en cada punto de corrección, considerando la recuperación elástica del acero inoxidable martensítico.

3.    Integrar un mecanismo de actuación lineal capaz de ejercer fuerzas de hasta 3 kN sobre el rotor, con control iterativo de la corrección hasta alcanzar una desviación lateral residual menor o igual a 0.10 mm.

4.    Diseñar un sistema de montaje intercambiable que admita rotores con interfaz de seis tornillos y con interfaz Center Lock sin modificar el resto del banco.

5.    Evaluar la repetibilidad y los límites del proceso en rotores estándar con diámetro de 140 mm a 220 mm y espesores de 1.5 mm a 2.0 mm.

Nota sobre la tolerancia objetivo. El valor de 0.10 mm se establece como criterio de aceptación por ser aproximadamente un tercio de la desviación máxima recomendada en la práctica de taller (0.3 mm), lo que deja margen frente a la tolerancia del montaje en la maza, y por ser el doble de la resolución de medición especificada (0.05 mm), lo que garantiza que el criterio de aceptación sea distinguible por el propio instrumento del sistema.

# **4. Hipótesis**

H1. Un sistema de medición por triangulación láser, sincronizado con un codificador angular, puede cuantificar la deformación lateral de rotores de acero inoxidable con una resolución menor a 0.05 mm y una repetibilidad suficiente para localizar, con precisión angular mejor a 2°, los puntos que requieren corrección.

H2. Un actuador lineal eléctrico de 3 kN con control de desplazamiento es suficiente para producir deformación plástica localizada y controlada en rotores de espesor comprendido entre 1.5 mm y 2.0 mm, sin reducir el espesor de la pista de frenado por debajo del mínimo especificado por el fabricante.

H3. Un modelo elastoplástico simplificado, fundamentado en el límite de fluencia y el módulo de Young del acero, permite predecir la recuperación elástica y reducir la deformación lateral por debajo de 0.10 mm en un número acotado de iteraciones, no mayor a cinco por punto de corrección.

H4. La corrección por deformación plástica localizada, aplicada dentro de los límites de carga anteriores, no introduce una variación de espesor detectable en la pista de frenado, por lo que el rotor conserva su condición de servicio.

  

# **5. Marco teórico**

## **5.1 Estado del arte**

La revisión del estado del arte se organiza en cuatro bloques, siguiendo los cuatro elementos que establece la guía de estilo —quién, cuándo, qué y dónde— (CETI, 2022). Los bloques corresponden a: sistemas de metrología de disco de freno, máquinas de corrección de disco por remoción de material, teoría y equipo de enderezado de chapa metálica, y herramienta manual para rotor de bicicleta.

### **5.1.1 Metrología de deformación en discos de freno**

Metrología de deformación en discos de freno. La empresa alemana Micro-Epsilon desarrolló el sistema capaNCDT DTV, destinado a la detección sin contacto de la variación de espesor (Disc Thickness Variation) en discos de freno automotrices. El sistema emplea pares de sensores capacitivos enfrentados que determinan el espesor por principio diferencial mientras el disco gira, obteniendo la desviación sobre toda la circunferencia; admite medición multipista simultánea y alcanza anchos de banda dinámicos de hasta 20 kHz, con interfaces analógicas, Ethernet y EtherCAT (Micro-Epsilon, s.f.). Su ámbito de aplicación son bancos de prueba, pruebas en carretera y talleres automotrices.

En la misma línea, Keyence ofrece cabezales láser de alta velocidad para la medición de excentricidad y vibración en piezas rotatorias, incluidos discos de freno en línea de producción (Keyence, s.f.), y Greening Inc. comercializa un sistema de mapeo de rotor que mide de forma automática tanto la variación de espesor como la excentricidad lateral en discos de automóvil y camioneta ligera.

La conclusión relevante para este trabajo es doble: por un lado, estos desarrollos confirman que la medición sin contacto de la geometría de un disco en rotación es una técnica madura, validada industrialmente y con resoluciones muy superiores a la requerida aquí; por otro, ninguno de estos sistemas corrige la pieza. Son instrumentos de diagnóstico y de control de calidad, con un costo incompatible con el nicho de la bicicleta.

### **5.1.2 Corrección de disco por remoción de material**

Corrección de disco por remoción de material. La vía tradicional para recuperar la geometría de un disco de freno en el sector automotriz es el mecanizado. La patente estadounidense US5549023A describe un torno para rectificado de disco sin desmontarlo del vehículo, con herramienta de corte y amortiguamiento de vibración. La patente europea EP0730512B1 documenta un método de rectificado de rotor mediante muelas abrasivas, con montaje entre puntos fijos para evitar que el propio amarre introduzca excentricidad. La patente EP0768147A1 describe una rectificadora de disco con dos muelas que se desplazan en paralelo respecto a un plano de referencia.

Estas soluciones son efectivas en el disco automotriz porque la diferencia entre el espesor nominal y el mínimo de servicio es de varios milímetros. En el rotor de bicicleta esa ventana es de décimas de milímetro (Feedback Sports, 2019), de manera que el rectificado no es transferible: la corrección de una deformación de medio milímetro consumiría por completo el margen de material disponible. Esta constatación es la que delimita el enfoque del presente trabajo hacia la deformación plástica sin remoción.

### **5.1.3 Enderezado de chapa por deformación elastoplástica**

Enderezado de chapa por deformación elastoplástica. El paralelo teórico más cercano al mecanismo de corrección propuesto se encuentra en la literatura de enderezado de placa y fleje metálico. Zhu, Zhang, Cheng y Wang (2025), del Centro de Investigación de Maquinaria Pesada de la Universidad de Ciencia y Tecnología de Taiyuan, China, publicaron en AIP Advances un modelo analítico del proceso de enderezado por rodillos que incorpora el efecto de herencia de esfuerzos residuales sobre la relación momento-curvatura. El modelo, construido por el método de integral de curvatura, fue validado contra experimentos y simulación por elemento finito con un error en esfuerzo residual inferior al 10 %.

El mismo grupo publicó previamente en Scientific Reports un método de cálculo del esfuerzo residual en el enderezado por rodillos de fleje delgado (Zhu, Wang y Wu, 2024), demostrando que el esfuerzo residual previo condiciona de manera determinante la redistribución de esfuerzos en las etapas posteriores de corrección. Este resultado es directamente aplicable al caso del rotor, donde cada iteración de corrección parte del estado residual dejado por la iteración anterior.

En cuanto a modelos de predicción de recuperación elástica, la literatura de conformado de chapa aporta formulaciones cerradas que relacionan la curvatura final con el límite de fluencia, el espesor y el módulo elástico del material. Estas formulaciones, desarrolladas para el conformado en prensa plegadora, se adaptan en la sección 5.3 del presente documento al caso de la corrección local sobre una geometría anular delgada.

### **5.1.4 Herramienta manual para rotor de bicicleta**

Herramienta manual para rotor de bicicleta. En el nicho específico de la bicicleta, el estado del arte es exclusivamente manual. Park Tool, fabricante estadounidense de herramienta de taller, comercializa el comparador DT-3 que se monta sobre un centrador de rueda y, con el accesorio DT-3i.2, incorpora un indicador de carátula con resolución de 0.01 mm que amplifica visualmente la desviación. La corrección se realiza con la horquilla DT-2.2, aplicando flexión manual en el punto identificado. El procedimiento documentado por el fabricante establece el criterio de aceptación de forma cualitativa: el rotor se considera suficientemente recto cuando la magnitud de la desviación es menor que el grosor de una tarjeta de presentación (Park Tool, 2025).

Es decir, aun disponiendo de un instrumento con resolución de 0.01 mm, el proceso de corrección no cierra el lazo sobre esa medición: el indicador sirve para localizar el defecto, no para dosificar la corrección. La magnitud de la fuerza aplicada y el desplazamiento impuesto quedan enteramente a criterio del operador, sin registro ni repetibilidad.

No se identificó, en la revisión de literatura académica, de patentes ni de producto comercial, ningún sistema automático de bajo costo orientado a rotor de bicicleta que integre medición de alta resolución y corrección por deformación plástica en lazo cerrado. Esta ausencia constituye la brecha que el presente proyecto busca ocupar.

### **5.1.5 Síntesis comparativa**

La Tabla 4 sintetiza la comparación entre las familias de sistemas revisadas y la propuesta del presente trabajo.

**Tabla 4**

_Comparación entre las familias de sistemas existentes y el prototipo propuesto._

|**Familia de sistema**|**Mide**|**Corrige**|**Método de corrección**|**Ámbito**|
|---|---|---|---|---|
|Metrología DTV automotriz (Micro-Epsilon, Keyence, Greening)|Sí, alta resolución|No|—|Industrial / banco de prueba|
|Torno y rectificadora de disco (US5549023A, EP0730512B1)|Parcialmente|Sí|Remoción de material|Taller automotriz|
|Enderezadoras de rodillos para chapa|No en línea|Sí|Flexión elastoplástica cíclica|Industria metalúrgica|
|Herramienta manual de bicicleta (Park Tool DT-3 / DT-2.2)|Sí, sin lazo|Sí|Flexión manual|Taller de bicicleta|
|Prototipo propuesto|Sí, 0.05 mm|Sí|Flexión plástica localizada en lazo cerrado|Taller de bicicleta|

## **5.2 Teoría 1: Medición sin contacto por triangulación láser**

El primer pilar teórico del proyecto es la medición sin contacto de la posición de una superficie mediante triangulación óptica.

Principio de operación. Un sensor de triangulación láser proyecta un haz colimado sobre la superficie a medir. La luz difundida por el punto de incidencia es recogida por una lente receptora situada a una distancia conocida del emisor —la línea base— y se enfoca sobre un detector matricial CMOS o sobre un detector sensible a la posición. La posición del punto luminoso sobre el detector es una función geométrica de la distancia entre el sensor y la superficie: al desplazarse la superficie a lo largo del eje óptico, la imagen se desplaza lateralmente sobre el detector. El emisor, el punto de incidencia y el detector forman un triángulo cuya resolución geométrica proporciona la distancia. La relación no es lineal, por lo que el controlador del sensor aplica una linealización interna y entrega una señal proporcional al desplazamiento dentro del rango nominal.

Parámetros característicos. El comportamiento del sensor queda descrito por cinco parámetros: la distancia de referencia o punto de trabajo, que es la separación nominal entre el sensor y la superficie; el rango de medición, que es la excursión admisible en torno a esa distancia; la resolución, que es el menor cambio de distancia que produce un cambio detectable en la salida; la repetibilidad, que es la dispersión de lecturas sucesivas sobre una misma condición; y el periodo de muestreo, que limita la velocidad a la que puede recorrerse la superficie.

Aplicación al perfil de deformación lateral. Para caracterizar un rotor, el sensor se monta con su eje óptico perpendicular al plano nominal de la pista de frenado, apuntando a un radio fijo dentro de la banda de contacto de la pastilla. El rotor gira solidario a un eje instrumentado con un codificador angular. Cada muestra del sensor se asocia a una posición angular θ, de modo que la adquisición completa de una revolución produce una función discreta d(θ) que describe la distancia sensor-superficie en función del ángulo.

La desviación lateral no es esta función directamente, sino su componente variable. El valor medio de d(θ) sobre la revolución corresponde a la posición nominal del plano del rotor y depende del montaje, no del defecto. Por ello se define el perfil de deformación como:

**r(θ) = d(θ) − d̄,     con     d̄ = (1/N) · Σ d(θᵢ)**

y la magnitud de la desviación lateral total, que es la cifra que se compara contra la tolerancia, como la diferencia entre el máximo y el mínimo del perfil:

**Runouttotal = máx[r(θ)] − mín[r(θ)]**

Descomposición armónica. El perfil r(θ) es una función periódica de periodo 2π y admite desarrollo en serie de Fourier. Su primer armónico corresponde a un plano inclinado respecto al eje de giro, defecto que típicamente proviene del montaje o de la maza y no del rotor; el segundo armónico corresponde a una deformación en silla de montar; y los armónicos superiores describen abolladuras localizadas. Esta descomposición permite separar el defecto corregible —los armónicos de orden superior, de origen local— del error de montaje, y evita que el sistema intente corregir plásticamente un desalineamiento que no está en la pieza.

Cadena de adquisición y resolución efectiva. Un aspecto que condiciona el diseño es que la resolución del sistema no es la del sensor, sino la del eslabón más débil de la cadena. El sensor seleccionado para este proyecto, de la serie FSD22, entrega salida analógica en lazo de corriente de 4 a 20 mA y en tensión de 0 a 5 V. Si esa señal se digitaliza con el convertidor de 12 bits integrado en un microcontrolador típico, sobre un rango de medición de, por ejemplo, 100 mm, la resolución de la conversión resulta:

**Δd = 100 mm / 2¹² = 100 mm / 4 096 = 0.0244 mm**

valor del mismo orden que la resolución objetivo de 0.05 mm, lo que dejaría apenas dos niveles de cuantización dentro del criterio de aceptación. Empleando en cambio un convertidor externo de 16 bits sobre el lazo de corriente:

**Δd = 100 mm / 2¹⁶ = 100 mm / 65 536 = 0.0015 mm**

se obtiene un margen holgado. Esta consideración justifica la inclusión de un convertidor analógico-digital dedicado en la lista de materiales y es un ejemplo del tipo de decisión que el modelo teórico permite tomar antes de la compra de componentes.

## **5.3 Teoría 2: Deformación elastoplástica y recuperación elástica**

El segundo pilar teórico es el comportamiento del acero más allá del límite de fluencia y, en particular, la recuperación elástica que acompaña a toda deformación plástica por flexión.

El fenómeno. Cuando se flexiona una lámina metálica, las fibras alejadas del eje neutro alcanzan el límite de fluencia antes que las cercanas. Al retirar la carga, la parte de la deformación asociada al comportamiento elástico se recupera, mientras que la componente plástica permanece. El resultado es que la pieza no conserva la curvatura impuesta durante la carga, sino una curvatura menor. Este retorno parcial es la recuperación elástica, conocida en la literatura de conformado como springback, y es la razón por la cual un rotor doblado exactamente hasta la posición deseada regresa, al soltarlo, a una posición intermedia entre la deformada y la corregida.

Formulación de la sobrecurvatura. Considérese una sección rectangular de ancho b y espesor t sometida a flexión pura. Su momento de inercia respecto al eje neutro es:

**I = b · t³ / 12**

Al descargar, la recuperación es puramente elástica y su curvatura asociada, por la relación momento-curvatura de la teoría de vigas, vale:

**Δ(1/R) = M / (E · I)**

Si la sección ha alcanzado la plastificación completa, el momento aplicado es el momento plástico Mp = σy · b · t² / 4. Sustituyendo ambas expresiones:

**Δ(1/R) = [σy · b · t² / 4] / [E · b · t³ / 12] = 3 · σy / (E · t)**

Este resultado es notable porque el ancho b se cancela: la curvatura que se recupera al descargar no depende del ancho de la zona deformada, únicamente del material y del espesor. La condición de corrección queda entonces expresada como una suma de curvaturas:

**1/Raplicada = 1/Rdeseada + 3 · σy / (E · t)**

Es decir, para dejar una curvatura permanente determinada hay que imponer durante la carga esa curvatura más un término de compensación fijo, función solo del material y del espesor.

Evaluación numérica. Para un acero AISI 410 con σy = 400 N/mm² y E = 190 000 N/mm², sobre un rotor de espesor t = 1.8 mm:

**3 · σy / (E · t) = 3 · (400 N/mm²) / [(190 000 N/mm²) · (1.8 mm)]**

**= 1 200 / 342 000 mm⁻¹ = 3.51 × 10⁻³ mm⁻¹**

lo que equivale a un radio de recuperación:

**Rrecuperación = 1 / (3.51 × 10⁻³ mm⁻¹) = 285 mm**

El significado físico es directo: al liberar la carga, la pieza se endereza en una cantidad equivalente a pasar de la curvatura impuesta a una curvatura menor en 3.51 × 10⁻³ mm⁻¹. Como las curvaturas de corrección buscadas son del mismo orden de magnitud, el término de compensación no es una corrección menor sino que domina el cálculo: la sobrecarrera que debe imponer el actuador es varias veces mayor que la corrección permanente buscada.

Sensibilidad al material. El término de compensación es proporcional al límite de fluencia. Un rotor templado con σy = 1 000 N/mm² requiere una compensación 2.5 veces mayor que uno recocido con σy = 400 N/mm², a igualdad de espesor. Dado que el límite de fluencia exacto de un rotor comercial no es dato conocido —los fabricantes no publican la condición de tratamiento—, el modelo no puede aplicarse en lazo abierto. Esta es precisamente la justificación del enfoque iterativo: la primera corrección se calcula con un valor nominal de σy, se mide el residual, y la relación entre la corrección comandada y la obtenida permite estimar el término de compensación real de esa pieza para las iteraciones siguientes.

Efecto Bauschinger y herencia de esfuerzos. Un segundo refinamiento proviene de la literatura de enderezado por rodillos. Cuando un material plastificado en un sentido se carga posteriormente en sentido opuesto, su límite de fluencia aparente disminuye; este es el efecto Bauschinger. Además, cada ciclo de carga deja un campo de esfuerzos residuales que condiciona la respuesta al ciclo siguiente (Zhu, Wang y Wu, 2024). En el contexto del prototipo esto implica dos consecuencias prácticas: primero, que el número de iteraciones sobre un mismo punto debe acotarse, ya que la respuesta del material se degrada con el ciclado; y segundo, que el modelo de compensación identificado en la primera iteración pierde validez si se alterna el sentido de la corrección, por lo que el algoritmo debe agrupar las correcciones por sentido antes de aplicarlas.

Límite de integridad de la pieza. Toda la formulación anterior presupone que la corrección se realiza por flexión y no por aplastamiento. Si la presión de contacto de la zapata excede localmente la resistencia del material, se produce una indentación que reduce el espesor de la pista de frenado. Para evitarlo, la zapata debe dimensionarse de modo que la presión de contacto p = F / (b · w), con w la longitud de contacto en dirección radial, permanezca por debajo del límite de fluencia del material. Con F = 3 000 N, b = 8 mm y w = 6 mm se obtiene p = 62.5 N/mm², valor muy inferior al límite de fluencia del acero del rotor, lo que confirma que el diseño opera en régimen de flexión y no de indentación.

## **5.4 Tecnologías aplicadas**

Los componentes seleccionados para la construcción del prototipo, y la función que desempeña cada uno dentro de la arquitectura, se describen a continuación.

Subsistema de medición. Sensor de desplazamiento láser CMOS de alta precisión de la serie FSD22, con salidas analógicas de 4 a 20 mA y de 0 a 5 V, orientado a aplicaciones de medición de espesor y planitud. La señal se digitaliza mediante un convertidor analógico-digital externo de 16 bits, por las razones de resolución expuestas en la sección 5.2.

Subsistema de posicionamiento angular. Motor paso a paso Cloudray Nema 23 con codificador integrado y par de retención de 3.0 N·m, operado en lazo cerrado. Con el paso nominal de 1.8° y microescalonamiento de 1/16 se obtienen 3 200 pasos por revolución, equivalentes a una resolución angular de 0.1125° por paso. Sobre un radio de medición r = 90 mm, esta resolución corresponde a un arco de:

**s = r · Δθ = (90 mm) · (0.1125° · π / 180°) = 0.177 mm**

resolución espacial suficiente para un muestreo de 360 puntos por revolución, es decir, un punto por grado. El codificador permite verificar que no se pierden pasos bajo la carga de reacción del actuador.

Subsistema de actuación. Actuador lineal eléctrico de 3 kN y recorrido corto, montado sobre guía lineal para garantizar rigidez lateral y evitar pandeo del vástago. Se integra una celda de carga en serie con el punto de contacto para establecer un límite de fuerza por software independiente del control de posición, lo que constituye la protección primaria contra la sobrecorrección.

Estructura y montaje. Bastidor fabricado en perfil tubular rectangular (PTR) soldado, con triangulación en el plano de aplicación de la carga. El eje principal se monta sobre rodamientos que absorben la componente axial de la reacción del actuador, de modo que el motor no soporta la carga de doblado sino únicamente el par de posicionamiento. El plato porta-rotor admite dos adaptadores intercambiables: uno con patrón de seis tornillos y otro con acoplamiento estriado Center Lock, lo que permite procesar ambos estándares sin modificar el resto del banco.

Control. Microcontrolador encargado de la adquisición sincronizada sensor-codificador, del cálculo del perfil y su descomposición armónica, de la ejecución del modelo de compensación y de la secuencia iterativa de corrección. La arquitectura es un lazo cerrado externo de geometría —medir, calcular, corregir, volver a medir— sobre dos lazos internos de posición, uno angular y uno lineal.

# **6. Método y técnicas de investigación**

## **6.1 Tipo de investigación**

El presente trabajo corresponde a una investigación de tipo experimental con componente descriptiva, orientada al desarrollo de un prototipo y a su validación empírica. La componente descriptiva se manifiesta en la caracterización del fenómeno —la distribución y magnitud de la deformación lateral en una población de rotores en condición de uso—, mientras que la componente experimental corresponde a la verificación de las hipótesis mediante la manipulación controlada de la variable de corrección y la medición del efecto resultante.

## **6.2 Población y muestra**

Población y muestra. La población de interés son los rotores de freno de disco de bicicleta fabricados en acero inoxidable de un solo material, con diámetros comprendidos entre 140 mm y 220 mm y espesores nominales entre 1.5 mm y 2.0 mm. La muestra se compone de un mínimo de diez rotores obtenidos de piezas de descarte de talleres de servicio locales, seleccionados bajo los siguientes criterios de inclusión: espesor medido por encima del mínimo especificado por el fabricante; ausencia de fisuras visibles; ausencia de decoloración por sobrecalentamiento; y deformación lateral inicial comprendida entre 0.3 mm y 1.5 mm. Se excluyen rotores de construcción compuesta con portadisco de aluminio, dado que el comportamiento elastoplástico del conjunto no corresponde al del modelo desarrollado.

## **6.3 Variables**

Variables. La variable independiente es el desplazamiento comandado al actuador en cada punto de corrección, expresado en milímetros. Las variables dependientes son la deformación lateral residual tras cada iteración, expresada en milímetros, y el número de iteraciones requeridas para alcanzar el criterio de aceptación. Las variables de control son la posición radial del punto de aplicación, el claro entre apoyos de la zapata, la velocidad de giro durante la adquisición y la temperatura ambiente. Las variables intervinientes no controlables, y que se registran para el análisis, son la marca y el modelo del rotor, su espesor medido y su historial de uso cuando este es conocido.

## **6.4 Instrumentos**

Instrumentos. La adquisición del perfil se realiza con el sensor láser del propio prototipo. Para la validación independiente de esa medición se emplea un comparador de carátula con resolución de 0.01 mm montado sobre soporte magnético, y para la verificación del espesor un micrómetro de exteriores con resolución de 0.01 mm, medido en al menos ocho posiciones angulares por rotor antes y después del proceso. Esta verificación cruzada es la que permite sostener la hipótesis H4, relativa a la conservación del espesor.

## **6.5 Procedimiento**

1.    Medición inicial. Montaje del rotor en el adaptador correspondiente, giro a velocidad constante y adquisición del perfil angular r(θ) promediado sobre al menos cinco revoluciones.

2.    Análisis del perfil. Sustracción del valor medio, descomposición armónica y separación del error de montaje respecto del defecto local. Identificación de la posición angular y la amplitud de los puntos que exceden la tolerancia objetivo.

3.    Cálculo de la corrección. Determinación de la sobrecurvatura requerida en cada punto mediante el modelo elastoplástico de la sección 5.3, empleando en la primera iteración un valor nominal del límite de fluencia.

4.    Aplicación de la deformación. Posicionamiento angular del punto de corrección frente a la zapata y avance del actuador hasta el desplazamiento calculado, con el límite de fuerza activo.

5.    Medición y iteración. Nueva adquisición del perfil, cálculo del residual y estimación del término de compensación real de la pieza a partir de la relación entre la corrección comandada y la obtenida. Repetición del ciclo hasta alcanzar el criterio de aceptación o hasta agotar el número máximo de iteraciones.

## **6.6 Análisis de datos**

Análisis de datos. Se aplica estadística descriptiva sobre las mediciones de deformación lateral antes y después del proceso: media, desviación estándar y rango. La comparación entre ambas condiciones se realiza mediante prueba t pareada, dado que cada rotor actúa como su propio control. La repetibilidad del subsistema de medición se evalúa mediante el coeficiente de variación de mediciones sucesivas sobre una misma pieza sin desmontarla, y la reproducibilidad mediante mediciones con desmontaje y remontaje intermedio, lo que permite separar la incertidumbre del instrumento de la del montaje. La eficacia del modelo de corrección se cuantifica mediante el número de iteraciones requeridas y la proporción de rotores de la muestra que alcanzan el criterio de aceptación.

## **6.7 Lugar y recursos**

Lugar y recursos. El desarrollo se realiza en las instalaciones del Centro de Enseñanza Técnica Industrial, plantel Colomos, en Zapopan, Jalisco. La fabricación de la estructura se lleva a cabo con equipo de corte y soldadura, y el ensamble e instrumentación en banco de trabajo con las herramientas manuales y de medición descritas. Los recursos financieros corresponden al presupuesto detallado en la sección de costos y son aportados por el sustentante.

## **6.8 Limitaciones**

•       Existe variabilidad significativa entre los materiales empleados por las distintas marcas, y la condición y el grado de deterioro de los rotores de la muestra pueden diferir de forma apreciable, lo que introduce dispersión en el número de iteraciones requeridas.

•       El límite de fluencia real de cada rotor no es un dato disponible, por lo que el modelo opera con un valor nominal corregido experimentalmente y no con una constante conocida del material.

•       El prototipo se valida sobre rotores de acero de construcción monomaterial; los resultados no son extrapolables a rotores compuestos con portadisco de aluminio ni a rotores con recubrimientos cerámicos.

•       La muestra disponible procede de piezas de descarte de talleres locales, lo que no constituye un muestreo aleatorio de la población de rotores en uso y puede sesgar la distribución de magnitudes de deformación hacia los casos más severos.

•       El efecto de la corrección sobre la vida a fatiga del rotor no se evalúa en este trabajo, por requerir ensayos de ciclado térmico y mecánico fuera del alcance temporal y material del proyecto. Esta queda señalada como línea de investigación futura.

  

# **7. Referencias**

Centro de Enseñanza Técnica Industrial. (2022). Guía de estilo de los documentos de titulación para las carreras de nivel superior (DI-VA-200-22-02, Rev. A). CETI.

Feedback Sports. (2019, 26 de agosto). Mechanic's corner: Disc brake rotor wear. https://feedbacksports.com/blogs/news/mechanic-s-corner-disc-brake-rotor-wear

Keyence Corporation. (s.f.). Vibration and runout measurement. Recuperado el 16 de septiembre de 2026, de https://www.keyence.com/products/measure/applications/displacement-measurement/vibration-and-runout.jsp

MakeItFrom. (2020, 30 de mayo). AISI 410 (S41000) stainless steel. https://www.makeitfrom.com/material-properties/AISI-410-S41000-Stainless-Steel

Micro-Epsilon Messtechnik. (s.f.). capaNCDT DTV: Measuring disc thickness variation. Recuperado el 16 de septiembre de 2026, de https://www.micro-epsilon.com/distance-sensors/capacitive-sensors/application-specific-systems/capancdt-dtv/

National Institute of Standards and Technology. (2016). Application of blue laser triangulation sensors for displacement measurement. NIST. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920007

Park Tool Company. (2025). Disc brake rotor truing. https://www.parktool.com/en-us/blog/repair-help/disc-brake-rotor-truing

SRAM LLC. (s.f.). Disc brake rotor overview. Recuperado el 16 de septiembre de 2026, de https://www.sram.com/en/learn/brake-welcome-guide/rotor-overview

Zhu, X., Wang, X. y Wu, H. (2024). Calculation method and analysis of residual stress in the strip bending roller straightening process. Scientific Reports, 14, 9127. https://doi.org/10.1038/s41598-024-59305-y

Zhu, X., Zhang, J., Cheng, Z. y Wang, X. (2025). Algorithm and analytical verification of roller straightening process model considering stress inheritance behavior. AIP Advances, 15(3), 035139. https://doi.org/10.1063/5.0253384

# **8. Anexos**

Se anexará al reporte final la documentación que complementa los apartados del presente protocolo:

•       Anexo A. Ficha técnica del sensor de desplazamiento láser serie FSD22: rango de medición, distancia de referencia, resolución, repetibilidad, periodo de muestreo, diámetro del haz y características de las salidas analógicas.

•       Anexo B. Ficha técnica del acero inoxidable AISI 410 y AISI 420: composición química, límite de fluencia, resistencia última, módulo de Young, coeficiente de Poisson y curvas esfuerzo-deformación en condición recocida y templada.

•       Anexo C. Memoria de cálculo completa del dimensionamiento del actuador: desarrollo algebraico del modelo de flexión en tres puntos, tabla de sensibilidad de la fuerza requerida frente a las variables b, t, L y σ_y, y justificación de la selección del componente.

•       Anexo D. Memoria de cálculo del modelo de recuperación elástica: desarrollo de la expresión de sobrecurvatura, tabla de valores del término de compensación para el intervalo de límites de fluencia y espesores considerado.

•       Anexo E. Planos de fabricación de la estructura en PTR, del eje principal y de los adaptadores intercambiables Center Lock y de seis tornillos, con cotas y tolerancias.

•       Anexo F. Diagrama eléctrico y de conexiones del sistema: alimentación, acondicionamiento de la señal del sensor, driver del motor, celda de carga y elementos de protección.

•       Anexo G. Diagrama de flujo del algoritmo de control y pseudocódigo de las rutinas de adquisición, descomposición armónica y cálculo iterativo de la corrección.

•       Anexo H. Formato de registro experimental por rotor: identificación de la pieza, espesor medido en ocho posiciones angulares, perfil de deformación inicial, correcciones aplicadas por iteración y perfil final.

•       Anexo I. Tablas de resultados crudos de deformación lateral antes y después del proceso para la totalidad de la muestra.