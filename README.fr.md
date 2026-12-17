🌐 [Español](README.md) · [English](README.en.md) · [中文简体](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

<p align="center"><img src="assets/readme-hero.svg" alt="Catalogue ouvert de livres — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/lucas-mateo-books-catalog) [![Pruebas](https://github.com/iglm/lucas-mateo-books-catalog/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/lucas-mateo-books-catalog/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/lucas-mateo-books-catalog?style=flat-square&color=f59e0b)](https://github.com/iglm/lucas-mateo-books-catalog/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Français</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profil de Lucas Mateo Tabares Franco</a></p>

# Catalogue ouvert de livres et d'articles

Catalogue ouvert et versionné de l'œuvre de **Lucas Mateo Tabares Franco**, ingénieur agronome colombien : **115 livres** et **14 842 articles** regroupés en **24 thèmes**, chacun lié à son dépôt Zenodo par DOI. Il sert à trouver et à décider en lisant seulement ce dépôt.

<!-- mcp-name: cloud.lucasmateo/lucas-mateo-books-catalog -->

## Architecture en un coup d'œil

```mermaid
flowchart LR
  A["✍️ Autor"] --> B["📚 115 libros"]
  A --> H["📰 14.842 artículos"]
  H --> I["🗂️ 24 temas"]
  I --> J["🧭 DECISIONES.md"]
  B --> C["🔗 DOI Zenodo verificado"]
  H --> C
  B --> D["🧾 JSON"]
  B --> E["📊 CSV"]
  B --> F["🧩 Servidor MCP"]
  C --> G["🌐 lucasmateo.cloud"]
```

## Ce qu'il comprend

| Formato | Para quién |
|---|---|
| README | Lectura y búsqueda humana |
| `catalog.json` | Datos estructurados completos |
| `catalog.csv` | Hojas de cálculo y análisis |
| Servidor MCP | Consulta por inteligencias artificiales |

## Livres et articles pour décider sans tout lire

Ce dépôt n'est plus seulement celui des livres : il réunit **115 livres** et **14 842 articles** de Zenodo regroupés en **24 thèmes**, au **2026-12-11**, pour que Lucas Mateo Tabares Franco décide en lisant seulement ce dépôt.

| Qué buscar | Abrir |
|---|---|
| Resumen para decidir: totales, temas, idiomas, más descargados y vacíos | [DECISIONES.md](DECISIONES.md) |
| Artículos agrupados por tema, una lista por tema | [articulos/README.md](articulos/README.md) |
| Buscar artículo por palabra, DOI o palabra clave | [articulos.csv](articulos.csv) · [articulos.json](articulos.json) |
| Libros con DOI | tabla de libros más abajo · [catalog.json](catalog.json) · [catalog.csv](catalog.csv) |

### Articles par thème

| Tema | Artículos | % | Abrir |
|---|---:|---:|---|
| Café | 1601 | 10.8 % | [ver lista](articulos/temas/cafe.md) |
| Granos, papa, yuca y tubérculos | 1564 | 10.5 % | [ver lista](articulos/temas/granos-tuberculos.md) |
| Otros frutales | 1309 | 8.8 % | [ver lista](articulos/temas/otros-frutales.md) |
| Otros temas | 1033 | 7.0 % | [ver lista](articulos/temas/otros-temas.md) |
| Cítricos y lima Tahití | 923 | 6.2 % | [ver lista](articulos/temas/citricos.md) |
| Aguacate | 757 | 5.1 % | [ver lista](articulos/temas/aguacate.md) |
| Plátano y banano | 726 | 4.9 % | [ver lista](articulos/temas/platano-banano.md) |
| Suelos, materia orgánica y encalado | 726 | 4.9 % | [ver lista](articulos/temas/suelos.md) |
| Sanidad vegetal y manejo de plagas | 677 | 4.6 % | [ver lista](articulos/temas/sanidad-vegetal.md) |
| Mango | 660 | 4.4 % | [ver lista](articulos/temas/mango.md) |
| Nutrición vegetal y fertilización | 636 | 4.3 % | [ver lista](articulos/temas/nutricion-fertilizacion.md) |
| Agua, riego y fertirriego | 612 | 4.1 % | [ver lista](articulos/temas/agua-riego.md) |
| Cacao | 581 | 3.9 % | [ver lista](articulos/temas/cacao.md) |
| Hortalizas | 561 | 3.8 % | [ver lista](articulos/temas/hortalizas.md) |
| Maracuyá y pasifloras | 482 | 3.2 % | [ver lista](articulos/temas/pasifloras.md) |
| Ganadería, pastos y forrajes | 479 | 3.2 % | [ver lista](articulos/temas/ganaderia-pastos.md) |
| Microbiología y bioinsumos | 318 | 2.1 % | [ver lista](articulos/temas/microbiologia-bioinsumos.md) |
| Costos, negocios y desarrollo rural | 230 | 1.5 % | [ver lista](articulos/temas/costos-negocios.md) |
| Biogás, residuos y energía rural | 220 | 1.5 % | [ver lista](articulos/temas/biogas-residuos.md) |
| Tecnología, IA, medición y datos | 210 | 1.4 % | [ver lista](articulos/temas/tecnologia-ia-datos.md) |
| Fisiología vegetal, poda y densidad | 194 | 1.3 % | [ver lista](articulos/temas/fisiologia.md) |
| Poscosecha, calidad e inocuidad | 169 | 1.1 % | [ver lista](articulos/temas/poscosecha-inocuidad.md) |
| Apicultura y polinizadores | 167 | 1.1 % | [ver lista](articulos/temas/apicultura.md) |
| Educación, método y publicación | 7 | 0.0 % | [ver lista](articulos/temas/educacion-metodo.md) |

Chaque article a un seul thème principal, culture spécifique d'abord, pour que les comptes totalisent 14 842 sans doublon. Langues : espagnol 7 658 et anglais 7 184. Méthode et limites dans [DECISIONES.md](DECISIONES.md).

## Données structurées

Le même catalogue, généré depuis la même source pour ne pas diverger :

- [`catalog.json`](catalog.json) — données structurées complètes (auteurs, thème, série, pages, DOI et état).
- [`catalog.csv`](catalog.csv) — tableau plat pour tableurs et analyse.

Le compte de ce README, du JSON et du CSV est identique : **115 livres**.

## Comment citer

Citez chaque livre par son DOI Zenodo, par exemple :

> Tabares Franco, L. M. (2026). *Título del libro*. Zenodo. https://doi.org/10.5281/zenodo.24721328

Pour citer ce catalogue dans son ensemble, liez ce dépôt et indiquez la date d'arrêté.

## Licence

Ce catalogue et ses métadonnées sont publiés sous licence MIT (voir [`LICENSE`](LICENSE)). Les livres liés conservent leurs propres licences sur Zenodo ; la licence MIT de ce dépôt ne change la licence d'aucune œuvre.

## Livres

| # | Título | Tema | Páginas | DOI (Zenodo) |
|---|---|---|---:|---|
| 1 | Plátano y banano — El cultivo científico de las musáceas en el trópico | Cultivos | 685 | [10.5281/zenodo.24721328](https://doi.org/10.5281/zenodo.24721328) |
| 2 | El cultivo científico del café — La caficultura del mundo desde la montaña colombiana | Cultivos | 1153 | [10.5281/zenodo.24720542](https://doi.org/10.5281/zenodo.24720542) |
| 3 | Aguacate Hass en el trópico de montaña: fundamentos científicos y manejo | Cultivos | 486 | [10.5281/zenodo.24719608](https://doi.org/10.5281/zenodo.24719608) |
| 4 | El cultivo científico del cacao en América tropical — Sistemas agroforestales, nutrición y calidad | Cultivos | 406 | [10.5281/zenodo.24719968](https://doi.org/10.5281/zenodo.24719968) |
| 5 | Lima ácida Tahití (Citrus latifolia) — Fundamentos científicos y manejo | Cultivos | 544 | [10.5281/zenodo.24721656](https://doi.org/10.5281/zenodo.24721656) |
| 6 | Materia orgánica y carbono del suelo tropical — El ciclo completo: entradas, fracciones, medición y manejo por cultivo | Suelo | 887 | [10.5281/zenodo.24403355](https://doi.org/10.5281/zenodo.24403355) |
| 7 | Nutrición vegetal — Fisiología de cada elemento | Nutrición vegetal | 556 | [10.5281/zenodo.24401125](https://doi.org/10.5281/zenodo.24401125) |
| 8 | Nutrición vegetal práctica — Análisis de suelos y foliar, los fertilizantes producto por producto y el cálculo de la dosis | Nutrición vegetal | 617 | [10.5281/zenodo.24712875](https://doi.org/10.5281/zenodo.24712875) |
| 9 | Nutrición aplicada — Programas por cultivo y etapa fenológica | Nutrición vegetal | 609 | [10.5281/zenodo.24714465](https://doi.org/10.5281/zenodo.24714465) |
| 10 | Pastos y forrajes — Establecimiento, manejo, medición y cálculo de la carga | Cultivos | 593 | [10.5281/zenodo.24711635](https://doi.org/10.5281/zenodo.24711635) |
| 11 | Regulación del pH y encalado de suelos tropicales — Diagnóstico de la acidez, cálculo de la cal y corrección del aluminio: el suelo ácido que vuelve a producir | Suelo | 651 | [10.5281/zenodo.24713030](https://doi.org/10.5281/zenodo.24713030) |
| 12 | Ácidos húmicos y sustancias húmicas — Ciencia, producción y uso responsable en la agricultura tropical | Suelo | 504 | [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631) |
| 13 | Microbiología del suelo y endomicrobiología de las plantas — Nutrición y sanidad vegetal desde la vida invisible | Suelo | 529 | [10.5281/zenodo.24712529](https://doi.org/10.5281/zenodo.24712529) |
| 14 | Endoterapia vegetal — Inyección al tronco y aplicación intravascular en frutales, palmas y arbolado: fundamentos, productos, protocolos por cultivo y regulación en Colombia | Sanidad vegetal | 203 | [10.5281/zenodo.24714268](https://doi.org/10.5281/zenodo.24714268) |
| 15 | Desarrollo rural con números — Formulación, evaluación y financiación de proyectos agropecuarios y rurales | Negocios rurales | 249 | [10.5281/zenodo.24719217](https://doi.org/10.5281/zenodo.24719217) |
| 16 | La fisiología vegetal de las altas densidades — Cuántas plantas por hectárea: la densidad, la geometría de siembra y el rendimiento medido en café y en los cultivos tropicales | Fisiología vegetal | 540 | [10.5281/zenodo.24716995](https://doi.org/10.5281/zenodo.24716995) |
| 17 | El internet de las cosas en la agricultura — Sensores, automatización y energía en la finca: equipo profesional y alternativa de bajo costo, función por función, con precisión medida y precios fechados | Tecnología agrícola | 622 | [10.5281/zenodo.24403624](https://doi.org/10.5281/zenodo.24403624) |
| 18 | La fisiología vegetal de la poda en frutales tropicales — Aguacate 'Hass' y 'Lorena', naranja, lima ácida Tahití y café: la ciencia del corte, de la herida al rebrote | Fisiología vegetal | 639 | [10.5281/zenodo.24716653](https://doi.org/10.5281/zenodo.24716653) |
| 19 | La ciencia de la aplicación de pesticidas — Del tanque a la hoja: calibración, boquillas, deriva y cobertura para que cada gota cuente, para aplicadores y técnicos de cultivos tropicales | Sanidad vegetal | 672 | [10.5281/zenodo.24713403](https://doi.org/10.5281/zenodo.24713403) |
| 20 | La planta avisa — Pronóstico de cosecha, KPI y decisiones: la analítica de la finca | Negocios rurales | 459 | [10.5281/zenodo.24403993](https://doi.org/10.5281/zenodo.24403993) |
| 21 | La ciencia del vivero sin tierra — Sustratos, pellets prensados y producción de plántulas en el trópico | Cultivos | 495 | [10.5281/zenodo.24404075](https://doi.org/10.5281/zenodo.24404075) |
| 22 | Insumos líquidos fabricados en finca — Biofermentos, caldos y extractos hechos en el taller de la finca: formulación, equipos y control de calidad para producir sin depender de la tienda | Sanidad vegetal | 1120 | [10.5281/zenodo.24715496](https://doi.org/10.5281/zenodo.24715496) |
| 23 | El cultivo científico del lulo en América tropical — Solanum quitoense Lam.: origen, manejo, sanidad y mercados de la naranjilla | Cultivos | 411 | [10.5281/zenodo.24722983](https://doi.org/10.5281/zenodo.24722983) |
| 24 | El agua en la agricultura tropical — Suelo, riego y drenaje, para la agricultura tropical del mundo | Suelo | 511 | [10.5281/zenodo.24717728](https://doi.org/10.5281/zenodo.24717728) |
| 25 | El cultivo científico del maracuyá en el trópico — Pasifloras de fruto para la agricultura tropical del mundo: maracuyá amarillo, gulupa, granadilla y curuba | Cultivos | 712 | [10.5281/zenodo.24723319](https://doi.org/10.5281/zenodo.24723319) |
| 26 | Poscosecha y calidad en cultivos tropicales — Fisiología, beneficio, cadena de frío y pérdidas en las cadenas tropicales del mundo | Tecnología agrícola | 555 | [10.5281/zenodo.24404559](https://doi.org/10.5281/zenodo.24404559) |
| 27 | El cultivo científico del maíz en el trópico — Fundamentos, manejo y sistemas de producción para la agricultura tropical del mundo | Cultivos | 552 | [10.5281/zenodo.24722240](https://doi.org/10.5281/zenodo.24722240) |
| 28 | El cultivo científico de la naranja y los cítricos dulces en el trópico — Naranja, mandarina y tangelo: variedades, patrones, nutrición y defensa frente al HLB | Cultivos | 601 | [10.5281/zenodo.24721884](https://doi.org/10.5281/zenodo.24721884) |
| 29 | Manejo de pastos y forrajes — La gestión del potrero: establecer, gestionar, medir y calcular cuánta tierra necesita cada animal | Cultivos | 668 | [10.5281/zenodo.24711914](https://doi.org/10.5281/zenodo.24711914) |
| 30 | Planes de fertilización por cultivo — Segunda edición ampliada: los programas completos para veintiséis cultivos tropicales: la dosis por etapa derivada del análisis de suelo, las tablas de ajuste, el muestreo y la capa de insumos fabricados en finca | Nutrición vegetal | 1518 | [10.5281/zenodo.24711359](https://doi.org/10.5281/zenodo.24711359) |
| 31 | El diagnóstico agronómico en la agricultura tropical — Plagas, enfermedades y desórdenes: reconocer, distinguir y decidir | Sanidad vegetal | 937 | [10.5281/zenodo.24714733](https://doi.org/10.5281/zenodo.24714733) |
| 32 | Manejo integrado de plagas y enfermedades en los cultivos tropicales — El sistema completo de decisión: prevenir, monitorear, decidir y actuar, con el químico como último recurso | Sanidad vegetal | 1266 | [10.5281/zenodo.24715001](https://doi.org/10.5281/zenodo.24715001) |
| 33 | El cultivo científico del tomate en el trópico — Invernadero y campo abierto: la planta, el clima, la nutrición y la sanidad para producir tomate todo el año | Cultivos | 611 | [10.5281/zenodo.24722622](https://doi.org/10.5281/zenodo.24722622) |
| 34 | El cultivo científico del mango en el trópico — La planta, el manejo, la sanidad y la cosecha, para la agricultura tropical del mundo | Cultivos | 507 | [10.5281/zenodo.24723957](https://doi.org/10.5281/zenodo.24723957) |
| 35 | El cultivo científico del fríjol en el trópico — Phaseolus vulgaris, arbustivo y voluble, y las leguminosas de grano tropicales | Cultivos | 654 | [10.5281/zenodo.24724472](https://doi.org/10.5281/zenodo.24724472) |
| 36 | Los bioestimulantes en la agricultura — Qué son, cómo actúan y qué evidencia hay: algas, melaza, aminoácidos, quitosano, silicio, extractos vegetales, sustancias húmicas y bioestimulantes microbianos en cultivos tropicales | Fisiología vegetal | 809 | [10.5281/zenodo.24717428](https://doi.org/10.5281/zenodo.24717428) |
| 37 | Fertirriego — La fertilización a través del riego como sistema completo: solución nutritiva, inyección, cálculo, programación por etapa y fertirriego por cultivo tropical | Suelo | 953 | [10.5281/zenodo.24714006](https://doi.org/10.5281/zenodo.24714006) |
| 38 | Las fermentaciones en la agricultura tropical: biofermentos, ensilajes y microorganismos que producen por usted | Suelo | 1032 | [10.5281/zenodo.24405509](https://doi.org/10.5281/zenodo.24405509) |
| 39 | Micotoxinas en los cultivos tropicales — Que ningún lote se pierda en puerto: las cinco toxinas que mandan (aflatoxinas, ocratoxina A, fumonisinas, zearalenona y tricotecenos), el muestreo que las revela, los límites de Codex, la Unión Europea, Estados Unidos, Brasil, Mercosur y Colombia, y la prevención de la finca al producto, para productores, técnicos y exportadores de maíz, maní, cacao y café | Tecnología agrícola | 647 | [10.5281/zenodo.24713714](https://doi.org/10.5281/zenodo.24713714) |
| 40 | Las berries en el trópico — Fresa, mora de Castilla, frambuesa, arándano y la uchuva andina en el trópico: fisiología sin invierno, sistemas de producción de altura y de costa, cosecha y mercados | Cultivos | 597 | [10.5281/zenodo.24724912](https://doi.org/10.5281/zenodo.24724912) |
| 41 | Costos y finanzas de la finca tropical — Cuánto cuesta producir cada cultivo, a qué precio vender sin perder y las plantillas para calcularlo en su propia finca | Negocios rurales | 435 | [10.5281/zenodo.24718860](https://doi.org/10.5281/zenodo.24718860) |
| 42 | Agua en pequeña escala: goteo, fertirriego y cosecha de agua para que el productor pequeño no pierda su cosecha en El Niño | Suelo | 367 | [10.5281/zenodo.24718277](https://doi.org/10.5281/zenodo.24718277) |
| 43 | Reguladores de crecimiento — Hormonas vegetales y reguladores comerciales para decidir qué aplicar, cuánto y cuándo en sus cultivos | Fisiología vegetal | 913 | [10.5281/zenodo.24715285](https://doi.org/10.5281/zenodo.24715285) |
| 44 | Suelos ácidos: el aluminio que frena sus cultivos — diagnosticarlo sin error, encalar con números y decidir entre corregir o convivir en el trópico colombiano | Suelo | 446 | [10.5281/zenodo.24713227](https://doi.org/10.5281/zenodo.24713227) |
| 45 | Keyline en la montaña: leer su ladera, repartir el agua hacia los filos secos y guardarla en el suelo — el sistema de Yeomans traducido, sin tractor, para el caficultor colombiano de finca pequeña | Suelo | 519 | [10.5281/zenodo.24716324](https://doi.org/10.5281/zenodo.24716324) |
| 46 | El riego técnico — El proceso completo, de la lámina a la nutrición: variables, fases, medición y acompañamiento para productores y técnicos de cultivos tropicales | Suelo | 543 | [10.5281/zenodo.24425849](https://doi.org/10.5281/zenodo.24425849) |
| 47 | La red subterránea: micorrizas, lombrices y fauna del suelo trabajando para sus cultivos — medir, alimentar y manejar la vida del suelo, para el productor y el técnico de la finca tropical | Suelo | 869 | [10.5281/zenodo.24718600](https://doi.org/10.5281/zenodo.24718600) |
| 48 | Granadilla después del Fusarium: cómo volver a producir la fruta de exportación con material limpio, injerto y suelo vivo — manual completo para el productor andino | Cultivos | 435 | [10.5281/zenodo.24516506](https://doi.org/10.5281/zenodo.24516506) |
| 49 | El limón común y el mandarino: decidir la especie, la zona y el sistema para producir limón en Colombia con el HLB presente y la cuenta clara | Cultivos | 120 | [10.5281/zenodo.24519493](https://doi.org/10.5281/zenodo.24519493) |
| 50 | Bioinsumos con evidencia: cómo saber si de verdad funcionan, en qué concentración viable, cómo registrarlos ante el ICA y cómo producirlos como negocio en Colombia | Suelo | 530 | [10.5281/zenodo.24520562](https://doi.org/10.5281/zenodo.24520562) |
| 51 | Guanábana que sí paga: el cultivo científico de la guanábana en el trópico | Cultivos | 411 | [10.5281/zenodo.24528033](https://doi.org/10.5281/zenodo.24528033) |
| 52 | Ganadería bovina tropical medida: producción, reproducción, sanidad y cuentas para que su hato de carne y leche rinda en números | Negocios rurales | 280 | [10.5281/zenodo.24532719](https://doi.org/10.5281/zenodo.24532719) |
| 53 | De la cosecha al embarque — Poscosecha operativa de los cultivos tropicales: protocolos por cultivo, umbrales de calidad y pérdidas medidas por eslabón, con el volumen completo de exportación del aguacate Hass, para productores, técnicos y exportadores | Tecnología agrícola | 63 | [10.5281/zenodo.24716030](https://doi.org/10.5281/zenodo.24716030) |
| 54 | Hidroponía café y cacao — El cultivo sin suelo donde la evidencia lo sostiene: vivero y almácigo con protocolos medidos, sistemas, solución nutritiva y fertilización automatizada, costos por metro cuadrado y el caso de estudio para beneficiarios y la provisión continua, para productores, técnicos y formuladores de proyectos | Cultivos | 107 | [10.5281/zenodo.24715834](https://doi.org/10.5281/zenodo.24715834) |
| 55 | Microbiología aplicada a los cultivos tropicales — Fermentaciones, biocontrol y biofertilizantes con la evidencia medida, cultivo por cultivo | Suelo | 70 | [10.5281/zenodo.24451842](https://doi.org/10.5281/zenodo.24451842) |
| 56 | Apicultura productiva: miel, polen, propóleo y abejas sin aguijón para montar un apiario que paga, medido colmena a colmena en la finca colombiana | Negocios rurales | 438 | [10.5281/zenodo.24458187](https://doi.org/10.5281/zenodo.24458187) |
| 57 | La vida invisible de la miel — Microbiología de la miel: microflora, maduración y fermentación con levaduras osmófilas, esporas y seguridad microbiológica, mieles de meliponas y actividad antimicrobiana del propóleo, con las mediciones de Colombia, para apicultores, meliponicultores, técnicos y responsables de inocuidad | Suelo | 228 | [10.5281/zenodo.24460192](https://doi.org/10.5281/zenodo.24460192) |
| 58 | El intestino que cultiva — Microbiología de los tractos intestinales de los insectos de los cultivos tropicales: la broca del café que detoxifica la cafeína con sus bacterias, la digestión simbiótica de la celulosa en termitas, pasadores y chisas, los simbiontes intestinales de abejas, meliponas y moscas de la fruta, y la paratransgénesis, con las mediciones de Colombia y América Latina, para entomólogos, agrónomos, apicultores y técnicos de cultivos tropicales | Suelo | 208 | [10.5281/zenodo.24461772](https://doi.org/10.5281/zenodo.24461772) |
| 59 | Hormigas arrieras: la biología, el mundo secreto bajo tierra y en los troncos, y la agricultura del hongo de Atta y Acromyrmex: su papel en el ecosistema y su afectación medida a los cultivos tropicales | Sanidad vegetal | 527 | [10.5281/zenodo.24711231](https://doi.org/10.5281/zenodo.24711231) |
| 60 | Café robusta en Colombia: sembrar o no sembrar canephora en tierras bajas — clones legales, regiones que sí dan, costos en pesos y comprador real antes de plantar la primera mata | Cultivos | 197 | [10.5281/zenodo.24545426](https://doi.org/10.5281/zenodo.24545426) |
| 61 | Polinizadores y abejas en la agricultura tropical | Cultivos | 443 | [10.5281/zenodo.24554056](https://doi.org/10.5281/zenodo.24554056) |
| 62 | La microbiología del beneficio del café | Tecnología agrícola | 325 | [10.5281/zenodo.24558929](https://doi.org/10.5281/zenodo.24558929) |
| 63 | Los nuevos frentes del café | Cultivos | 447 | [10.5281/zenodo.24571809](https://doi.org/10.5281/zenodo.24571809) |
| 64 | Café premium en baja altitud | Cultivos | 259 | [10.5281/zenodo.24566278](https://doi.org/10.5281/zenodo.24566278) |
| 65 | La planta bajo estrés — Fisiología del estrés en los cultivos tropicales | Fisiología vegetal | 619 | [10.5281/zenodo.24586139](https://doi.org/10.5281/zenodo.24586139) |
| 66 | Medir para decidir — Método general de medición en la finca tropical: elección de variable, muestreo, calibración, error conocido, registros y umbrales propios | Negocios rurales | 191 | [10.5281/zenodo.24614262](https://doi.org/10.5281/zenodo.24614262) |
| 67 | Penicillium como fábrica — Metabolitos, enzimas, ácidos orgánicos, quesos madurados y control estricto de micotoxinas, de la escala industrial a la pequeña escala | Tecnología agrícola | 164 | [10.5281/zenodo.24619152](https://doi.org/10.5281/zenodo.24619152) |
| 68 | Inocuidad microbiológica de alimentos en el trópico: patógenos, límites normativos, muestreo, puntos de control y eficacia verificada de la finca a la mesa | Tecnología agrícola | 218 | [10.5281/zenodo.24725510](https://doi.org/10.5281/zenodo.24725510) |
| 69 | Biotecnología microbiana aplicada: fermentaciones, biorreactores, mejora de cepas, producción de metabolitos y enzimas a escala, y aplicaciones industriales y ambientales | Tecnología agrícola | 203 | [10.5281/zenodo.24631458](https://doi.org/10.5281/zenodo.24631458) |
| 70 | Manejo ecológico del suelo en la agricultura tropical: materia orgánica, estructura, coberturas, rotaciones, enmiendas y biología manejable del suelo | Suelo | 213 | [10.5281/zenodo.24636769](https://doi.org/10.5281/zenodo.24636769) |
| 71 | Micorrizas especializadas en el trópico: biología de la simbiosis, intercambio fósforo–carbono, inoculantes locales y comerciales, y evidencia real por cultivo | Suelo | 220 | [10.5281/zenodo.24640481](https://doi.org/10.5281/zenodo.24640481) |
| 72 | Microbiología del agua en la finca tropical: calidad microbiológica para riego y consumo, biopelículas en tuberías y tanques, patógenos hídricos, tratamientos y límites normativos vigentes | Suelo | 223 | [10.5281/zenodo.24645806](https://doi.org/10.5281/zenodo.24645806) |
| 73 | El volumen de la rizósfera: cuánto suelo gobierna la raíz, exudados y costo de carbono, ensamblaje microbiano e ingeniería práctica de la zona radical en el trópico | Suelo | 217 | [10.5281/zenodo.24652648](https://doi.org/10.5281/zenodo.24652648) |
| 74 | Galleria mellonella y biorremediación: degradación de ceras y plásticos, debate enzimas–microbiota, bioseguridad apícola y tasas medidas de descontaminación | Tecnología agrícola | 196 | [10.5281/zenodo.24658334](https://doi.org/10.5281/zenodo.24658334) |
| 75 | Inteligencia artificial en la academia: escritura científica, búsqueda y síntesis de literatura, revisión por pares, docencia, integridad y detección con evidencia verificada | Tecnología agrícola | 222 | [10.5281/zenodo.24664406](https://doi.org/10.5281/zenodo.24664406) |
| 76 | Producción de setas orellana: el cultivo de Pleurotus como sistema productivo en el trópico | Cultivos | 403 | [10.5281/zenodo.24509055](https://doi.org/10.5281/zenodo.24509055) |
| 77 | El cultivo del shiitake: la producción de Lentinula edodes en madera — troncos y bloques de aserrín — como sistema productivo para el trópico de altura: biología, inoculación, fructificación por oleadas, poscosecha y empresa | Cultivos | 259 | [10.5281/zenodo.24509535](https://doi.org/10.5281/zenodo.24509535) |
| 78 | Del análisis de suelo al plan de fertilización: diagnóstico, encalado, cálculo, aplicación y rentabilidad en la agricultura tropical | Nutrición vegetal | 299 | [10.5281/zenodo.24496455](https://doi.org/10.5281/zenodo.24496455) |
| 79 | El cultivo científico de la piña en el trópico: suelo, semilla, nutrición y la inducción floral con evidencia medida | Cultivos | 152 | [10.5281/zenodo.24725003](https://doi.org/10.5281/zenodo.24725003) |
| 80 | Ecología química e inmunidad de la planta: metabolitos de defensa, señalización jasmonato–salicilato, interacciones planta–herbívoro–enemigo natural y aplicaciones con evidencia medida | Sanidad vegetal | 307 | [10.5281/zenodo.24681949](https://doi.org/10.5281/zenodo.24681949) |
| 81 | El cultivo científico de la papa en el trópico de altura: suelo, semilla sana, nutrición y sanidad con evidencia medida | Cultivos | 139 | [10.5281/zenodo.24714551](https://doi.org/10.5281/zenodo.24714551) |
| 82 | Estadística esencial con inteligencia artificial para experimentar en microbiología y agronomía: diseño experimental desde cero, réplicas verdaderas y potencia, conteos microbianos, ANOVA y lectura crítica del cálculo de la IA | Tecnología agrícola | 192 | [10.5281/zenodo.24667283](https://doi.org/10.5281/zenodo.24667283) |
| 83 | Estadística avanzada con inteligencia artificial para experimentar en microbiología y agronomía: parcelas divididas y modelos mixtos, modelos generalizados para conteos y proporciones, curvas dosis–respuesta y de crecimiento microbiano, superficies de respuesta y diseños de mezclas, datos de secuenciación y metagenómica, y auditoría del análisis asistido por IA | Tecnología agrícola | 197 | [10.5281/zenodo.24677456](https://doi.org/10.5281/zenodo.24677456) |
| 84 | Salud del suelo sin laboratorio: cromatografía de Pfeiffer, harinas de roca y remineralización, e indicadores de campo que sí predicen | Suelo | 337 | [10.5281/zenodo.24689291](https://doi.org/10.5281/zenodo.24689291) |
| 85 | Trofobiosis sometida a evidencia: nutrición mineral, disbiosis y sanidad vegetal — qué está medido, qué es plausible y qué sigue siendo hipótesis | Sanidad vegetal | 180 | [10.5281/zenodo.24696688](https://doi.org/10.5281/zenodo.24696688) |
| 86 | Malezas en los cultivos tropicales: identificación, biología y manejo integrado que sí funciona | Sanidad vegetal | 109 | [10.5281/zenodo.24749915](https://doi.org/10.5281/zenodo.24749915) |
| 87 | La cuenta del café: costos y finanzas del cafetal colombiano, renglón por renglón y carga por carga | Negocios rurales | 85 | [10.5281/zenodo.24725550](https://doi.org/10.5281/zenodo.24725550) |
| 88 | La cuenta del plátano y el banano: costos y finanzas de las musáceas colombianas, racimo por racimo y caja por caja | Negocios rurales | 203 | [10.5281/zenodo.24730126](https://doi.org/10.5281/zenodo.24730126) |
| 89 | La cuenta del aguacate: costos y finanzas del Hass colombiano, kilo por kilo y contenedor por contenedor | Negocios rurales | 275 | [10.5281/zenodo.24733592](https://doi.org/10.5281/zenodo.24733592) |
| 90 | La cuenta del cacao: costos y finanzas del cacaotal campesino y agroforestal colombiano, mazorca por mazorca y kilo por kilo | Negocios rurales | 317 | [10.5281/zenodo.24736269](https://doi.org/10.5281/zenodo.24736269) |
| 91 | El cultivo científico de la caña panelera en el trópico: suelo, semilla, nutrición y trapiche con evidencia medida | Cultivos | 200 | [10.5281/zenodo.24717189](https://doi.org/10.5281/zenodo.24717189) |
| 92 | El cultivo científico del arroz en el trópico: suelo, semilla, nutrición y agua con evidencia medida | Cultivos | 207 | [10.5281/zenodo.24720293](https://doi.org/10.5281/zenodo.24720293) |
| 93 | El cultivo científico de la yuca en el trópico: suelo, semilla, nutrición y la estaca sana con evidencia medida | Cultivos | 260 | [10.5281/zenodo.24735528](https://doi.org/10.5281/zenodo.24735528) |
| 94 | El cultivo científico del banano en el trópico: suelo, hijuelo sano, nutrición y sanidad con evidencia medida | Cultivos | 219 | [10.5281/zenodo.24737583](https://doi.org/10.5281/zenodo.24737583) |
| 95 | Mecanización agrícola para la finca tropical: selección, calibración, costos y mantenimiento | Tecnología agrícola | 136 | [10.5281/zenodo.24742469](https://doi.org/10.5281/zenodo.24742469) |
| 96 | Fitomejoramiento y genética aplicada para el agrónomo de campo: elegir, evaluar y multiplicar el material vegetal | Tecnología agrícola | 72 | [10.5281/zenodo.24749300](https://doi.org/10.5281/zenodo.24749300) |
| 97 | Certificaciones y buenas prácticas agrícolas: el pasaporte de la finca a los mercados que pagan | Negocios rurales | 83 | [10.5281/zenodo.24757424](https://doi.org/10.5281/zenodo.24757424) |
| 98 | La cuenta de la naranja: costos y finanzas de los cítricos y la naranja en el trópico, renglón por renglón y kilo por kilo | Negocios rurales | 84 | [10.5281/zenodo.24765054](https://doi.org/10.5281/zenodo.24765054) |
| 99 | La cuenta del mango: costos y finanzas del mango en el trópico, renglón por renglón y kilo por kilo | Negocios rurales | 97 | [10.5281/zenodo.24761315](https://doi.org/10.5281/zenodo.24761315) |
| 100 | Costos y finanzas de la granadilla | Negocios rurales | 41 | [10.5281/zenodo.24783567](https://doi.org/10.5281/zenodo.24783567) |
| 101 | Costos y finanzas de la Lima ácida Tahití | Negocios rurales | 54 | [10.5281/zenodo.24779490](https://doi.org/10.5281/zenodo.24779490) |
| 102 | Las variedades del mango en el trópico: origen, domesticación, germoplasma y la elección de la variedad | Cultivos | 76 | [10.5281/zenodo.24788170](https://doi.org/10.5281/zenodo.24788170) |
| 103 | La floración y el cuajado del mango en el trópico: inducción, polinización y retención con evidencia medida | Cultivos | 99 | [10.5281/zenodo.24797264](https://doi.org/10.5281/zenodo.24797264) |
| 104 | El suelo y la nutrición del mango en el trópico: el elemento, el síntoma y el reparto, con evidencia medida | Cultivos | 101 | [10.5281/zenodo.24902248](https://doi.org/10.5281/zenodo.24902248) |
| 105 | La cuenta del pasto y el hato: costos y finanzas de la ganadería bovina colombiana, litro por litro y kilo por kilo | Negocios rurales | 296 | [10.5281/zenodo.24891563](https://doi.org/10.5281/zenodo.24891563) |
| 106 | Producción de biogás en caneca para la finca: Del estiércol, la pulpa de café y los residuos de fruta a la electricidad | Tecnología agrícola | 236 | [10.5281/zenodo.24972625](https://doi.org/10.5281/zenodo.24972625) |
| 107 | La fisiología de la hoja — Fotosíntesis, transpiración y la hoja como sensor en los cultivos tropicales | Fisiología vegetal | 131 | [10.5281/zenodo.24882006](https://doi.org/10.5281/zenodo.24882006) |
| 108 | La fisiología del fruto — Desarrollo, llenado y maduración en planta en los cultivos tropicales | Fisiología vegetal | 144 | [10.5281/zenodo.24883041](https://doi.org/10.5281/zenodo.24883041) |
| 109 | La fisiología de la raíz — Arquitectura, absorción y señales raíz–parte aérea en los cultivos tropicales | Fisiología vegetal | 144 | [10.5281/zenodo.24913046](https://doi.org/10.5281/zenodo.24913046) |
| 110 | La cuenta de la mora: costos y finanzas de la mora de Castilla campesina y las berries de altura colombianas, canastilla por canastilla y kilo por kilo | Negocios rurales | 179 | [10.5281/zenodo.24914318](https://doi.org/10.5281/zenodo.24914318) |
| 111 | La cuenta del maíz: costos y finanzas del maíz tecnificado y el tradicional campesino en Colombia, tonelada por tonelada y hectárea por hectárea | Negocios rurales | 183 | [10.5281/zenodo.24914422](https://doi.org/10.5281/zenodo.24914422) |
| 112 | El HLB y la sanidad de los cítricos en el trópico: greening, psílido y defensa con evidencia medida | Sanidad vegetal | 58 | [10.5281/zenodo.24914611](https://doi.org/10.5281/zenodo.24914611) |
| 113 | Plantain and Banana — The Scientific Cultivation of Musaceae in the Tropics | Cultivos | 417 | [10.5281/zenodo.24931739](https://doi.org/10.5281/zenodo.24931739) |
| 114 | Costs and Finance of the Tropical Farm — How Much It Costs to Produce Each Crop, at What Price to Sell Without Losing, and the Templates to Calculate It on Your Own Farm | Negocios rurales | 294 | [10.5281/zenodo.24930259](https://doi.org/10.5281/zenodo.24930259) |
| 115 | The Scientific Cultivation of Coffee — The World's Coffee Growing from the Colombian Mountains | Cultivos | 737 | [10.5281/zenodo.24932899](https://doi.org/10.5281/zenodo.24932899) |

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Source du catalogue

Ce dépôt est la **source unique et versionnée** du catalogue de l'œuvre de **Lucas Mateo Tabares Franco**. Le site de l'auteur, [lucasmateo.cloud](https://lucasmateo.cloud), et toute page accessible aux IA doivent consommer [`catalog.json`](catalog.json) de ce dépôt (titre exact, auteurs, thème, série, pages, DOI et état) au lieu de tenir une liste parallèle, pour que le compte ne diverge pas. Les dépôts complets vivent sur [Zenodo](https://zenodo.org) et se citent par DOI. Consommer le catalogue ne déploie pas le site : tout déploiement exige l'ordre exprès de l'auteur.

## Écosystème de Lucas Mateo Tabares Franco

- [agro-field-tools](https://github.com/iglm/agro-field-tools) — calculateurs de terrain liés depuis les livres et cours.
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — vérification et gouvernance d'agents d'IA.
- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera, logiciel de gestion de ferme.
- Site de l'auteur : [lucasmateo.cloud](https://lucasmateo.cloud)

## Usage et maintenance

Il est consommé par le site, la page accessible aux IA, le podcast de chapitres et tout étudiant ou IA devant citer avec le DOI correct. Il se met à jour dans la même mission qui clôt un nouveau livre ou corrige un DOI : README, JSON et CSV sont régénérés ensemble et le compte doit rester identique dans les trois.

## Serveur MCP (pour intelligences artificielles)

Ce catalogue peut aussi être consulté comme serveur MCP en lecture seule (stdio, JSON-RPC, Python ≥ 3.11, zéro dépendance), pour que tout assistant demande les livres sans inventer titres ni DOI : chaque réponse vient littéralement de [`catalog.json`](catalog.json).

Outils disponibles :

- `buscar_libros` — recherche en texte libre dans titre, auteurs, thème, série, id ou DOI, sans distinguer accents ni casse.
- `listar_por_tema` — livres d'un thème exact, avec les thèmes disponibles.
- `listar_por_serie` — livres d'une série exacte, avec les séries disponibles.
- `detalle_libro` — détail complet d'un livre par DOI, titre ou id.
- `estadisticas_catalogo` — compte total, livres avec DOI, pages, auteurs et distribution par thème, série et état.

### L'exécuter depuis ce dépôt

```bash
PYTHONPATH=src python3 -m lucas_mateo_books_catalog
```

### Exemple de configuration MCP

Quand le paquet sera publié sur PyPI (il ne l'est pas encore), la configuration dans un client MCP sera :

```json
{
  "mcpServers": {
    "lucas-mateo-books-catalog": {
      "command": "uvx",
      "args": ["--from", "lucas-mateo-books-catalog", "lucas-mateo-books-catalog-mcp"]
    }
  }
}
```

En attendant, depuis une copie locale de ce dépôt :

```json
{
  "mcpServers": {
    "lucas-mateo-books-catalog": {
      "command": "python3",
      "args": ["-m", "lucas_mateo_books_catalog"],
      "env": { "PYTHONPATH": "/ruta/al/repositorio/src" }
    }
  }
}
```

Le brouillon de fiche pour le registre MCP est dans [`server.json`](server.json) avec le nom `cloud.lucasmateo/lucas-mateo-books-catalog` ; il n'a encore été publié ni sur PyPI ni dans le registre. La licence MIT couvre ce catalogue, ses métadonnées et le serveur ; les livres liés conservent leurs propres licences sur Zenodo.

## Règles de fer, modèle de DOI et recherche locale

Ce catalogue est régi par les règles de fer de la maison de **Lucas Mateo Tabares Franco** : sans preuve, rien n'est terminé (les comptes de livres et d'articles et le serveur MCP se vérifient avec les tests de `tests/` en CI à chaque changement) ; si l'on ne sait pas, on consulte avant d'inventer (un DOI non vérifié est marqué [por verificar] et n'entre pas comme vérifié) ; l'erreur s'admet d'abord dans la correction ; ce qui est corrigé ne se répète pas car cela devient un test le même jour ; et jamais de secrets dans les fichiers. Auteur complet toujours : Lucas Mateo Tabares Franco. Licence MIT pour le catalogue et ses métadonnées ; chaque œuvre conserve la sienne sur Zenodo.

Tout livre ou article qui entre ou se corrige utilise ce modèle fixe :

```text
Título: [exacto, contrastado título contra título en Zenodo]
Autores: [completos, sin abreviar a Lucas Mateo Tabares Franco]
DOI: [10.5281/zenodo.NNNNNNNN, resuelto y re-leído | [por verificar]]
Grupo: [libro o artículo] · Tema principal: [uno solo, cultivo primero]
Conteos: [README, JSON y CSV actualizados en el mismo commit y sumando]
Prueba: [tests/ en verde en CI antes de declarar el corte]
```

**Recherche sémantique locale (usage suggéré, optionnel) :** qui veut chercher par sens et pas seulement par mot peut construire son propre index local avec turbovec sur `catalog.json` et `articulos.json` sur sa machine. L'index est un artefact personnel : il ne se monte ni dans ce dépôt ni dans aucun service, et encore moins les index construits sur du matériel privé. Le catalogue public reste la source ; l'index local accélère seulement la recherche du DOI correct à citer.

## 🔀 Flux de travail

Ces trois diagrammes montrent comment le catalogue s'organise, comment une personne ou une intelligence artificielle l'utilise et comment on vérifie que README, JSON, CSV et serveur MCP ne racontent jamais des histoires différentes.

### 1. Architecture

Une seule source de données alimente toutes les sorties. Chaque livre vit sur Zenodo avec son DOI ; ce dépôt garde les métadonnées et les sert en quatre formats qui ne doivent pas diverger.

```mermaid
flowchart LR
  A["📚 Libros depositados en Zenodo"] --> B["🔗 DOI verificado por libro"]
  B --> C["🗂️ Fuente única del catálogo"]
  C --> D["📄 README para lectura humana"]
  C --> E["🧾 catalog.json estructurado"]
  C --> F["📊 catalog.csv para hojas de cálculo"]
  C --> G["🧩 Servidor MCP de solo lectura"]
  D --> H["👩‍🌾 Lectoras y lectores"]
  E --> I["💻 Programas y análisis"]
  F --> I
  G --> J["🤖 Inteligencias artificiales"]
  B --> K["🌐 lucasmateo.cloud"]
```

### 2. Flux de travail et usage pas à pas

```mermaid
flowchart TD
  A["1. Buscar por tema, título o serie"] --> B{"¿Cómo consultas?"}
  B -->|Persona| C["2. Revisar la tabla del README"]
  B -->|Programa o IA| D["2. Consultar catalog.json, catalog.csv o el MCP"]
  C --> E["3. Abrir el DOI del libro elegido"]
  D --> E
  E --> F["4. Confirmar en Zenodo título y autoría"]
  F --> G["5. Descargar el libro completo"]
  G --> H["6. Citar siempre por su DOI"]
```

### 3. Vérification et qualité

Aucune sortie ne se corrige à la main séparément : si quelque chose ne colle pas, on corrige la source et on régénère README, JSON et CSV ensemble.

```mermaid
flowchart TD
  A["📥 Libro nuevo o dato corregido"] --> B{"¿El DOI resuelve en Zenodo?"}
  B -->|No| X["⛔ No entra al catálogo"]
  B -->|Sí| C{"¿Título, autoría y páginas coinciden con el depósito?"}
  C -->|No| Y["↩️ Corregir en la fuente única"]
  Y --> B
  C -->|Sí| D["🔄 Regenerar README, JSON y CSV desde la fuente"]
  D --> E{"¿El conteo es idéntico en los tres formatos?"}
  E -->|No| Y
  E -->|Sí| F["🧪 Probar el servidor MCP"]
  F --> G["✅ Publicar con evidencia de la verificación"]
```

---

*Clôture (révision 2026-12-13) : actif et maintenu par la maison. Usage : chercher par thème ou titre et toujours citer le DOI de l'œuvre choisie. Sans clés, tokens ni données privées dans ce README ; les secrets vivent hors du dépôt, dans le coffre sécurisé. Auteur : Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est gratuit et open source sous sa licence, et il le restera. S'il vous est utile et que vous voulez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Donner n'est pas requis pour l'utiliser, n'achète ni fonctions ni support, et ne change pas la licence.

- **Binance Pay ID (UID Binance) :** `73300140`

<details>
<summary>Don en cryptomonnaies</summary>

- **USDT (réseau BEP20 / BNB Smart Chain) :** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin) :** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20 ; dépôt minimum >0,99 TRX) :** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Utilisez uniquement le réseau indiqué pour chaque actif ; envoyer par un autre réseau peut causer la perte des fonds.
</details>
