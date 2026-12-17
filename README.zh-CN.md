🌐 [Español](README.md) · [English](README.en.md) · [中文简体](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

<p align="center"><img src="assets/readme-hero.svg" alt="开放图书目录 — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/lucas-mateo-books-catalog) [![Pruebas](https://github.com/iglm/lucas-mateo-books-catalog/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/lucas-mateo-books-catalog/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/lucas-mateo-books-catalog?style=flat-square&color=f59e0b)](https://github.com/iglm/lucas-mateo-books-catalog/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>中文简体</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco 的主页</a></p>

# 开放图书与文章目录

哥伦比亚农艺工程师 **Lucas Mateo Tabares Franco** 作品的开放、带版本目录：**115 本书**和 **14,842 篇文章**，分为 **24 个主题**，每一项都通过 DOI 链接到其 Zenodo 存档。只需阅读本仓库即可查找和决策。

<!-- mcp-name: cloud.lucasmateo/lucas-mateo-books-catalog -->

## 架构一览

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

## 包含内容

| Formato | Para quién |
|---|---|
| README | Lectura y búsqueda humana |
| `catalog.json` | Datos estructurados completos |
| `catalog.csv` | Hojas de cálculo y análisis |
| Servidor MCP | Consulta por inteligencias artificiales |

## 无需读完即可决策的图书与文章

本仓库不再只是图书：它汇集了 Zenodo 的 **115 本书**和 **14,842 篇文章**，分为 **24 个主题**，截至 **2026-12-11**，让 Lucas Mateo Tabares Franco 只读本仓库即可决策。

| Qué buscar | Abrir |
|---|---|
| Resumen para decidir: totales, temas, idiomas, más descargados y vacíos | [DECISIONES.md](DECISIONES.md) |
| Artículos agrupados por tema, una lista por tema | [articulos/README.md](articulos/README.md) |
| Buscar artículo por palabra, DOI o palabra clave | [articulos.csv](articulos.csv) · [articulos.json](articulos.json) |
| Libros con DOI | tabla de libros más abajo · [catalog.json](catalog.json) · [catalog.csv](catalog.csv) |

### 按主题的文章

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

每篇文章只有一个主要主题，具体作物优先，因此计数总和为 14,842 且不重复。语言：西班牙语 7,658，英语 7,184。方法与限制见 [DECISIONES.md](DECISIONES.md)。

## 结构化数据

同一目录，由同一来源生成，以免不一致：

- [`catalog.json`](catalog.json) — 完整结构化数据（作者、主题、系列、页数、DOI 和状态）。
- [`catalog.csv`](catalog.csv) — 供电子表格和分析的平面表。

本 README、JSON 和 CSV 的计数相同：**115 本书**。

## 如何引用

按 Zenodo DOI 引用每本书，例如：

> Tabares Franco, L. M. (2026). *Título del libro*. Zenodo. https://doi.org/10.5281/zenodo.24721328

如引用本目录整体，请链接本仓库并注明截止日期。

## 许可证

本目录及其元数据以 MIT 许可证发布（见 [`LICENSE`](LICENSE)）。所链接图书在 Zenodo 保留各自许可证；本仓库的 MIT 许可证不改变任何作品的许可证。

## 图书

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
## 目录来源

本仓库是 **Lucas Mateo Tabares Franco** 作品目录的**唯一带版本来源**。作者网站 [lucasmateo.cloud](https://lucasmateo.cloud) 和任何可供 AI 访问的页面都应使用本仓库的 [`catalog.json`](catalog.json)（确切标题、作者、主题、系列、页数、DOI 和状态），而不是维护平行列表，以免计数不一致。完整存档位于 [Zenodo](https://zenodo.org)，按 DOI 引用。使用目录并不部署网站：任何部署都需要作者的明确命令。

## Lucas Mateo Tabares Franco 的生态系统

- [agro-field-tools](https://github.com/iglm/agro-field-tools) — 从图书和课程链接的田间计算器。
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — AI 智能体的验证与治理。
- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera，农场管理软件。
- 作者网站：[lucasmateo.cloud](https://lucasmateo.cloud)

## 使用与维护

它供网站、AI 可访问页面、章节播客以及任何需要以正确 DOI 引用的学生或 AI 使用。它在完成新书或更正 DOI 的同一任务中更新：README、JSON 和 CSV 一起重新生成，三者计数必须保持相同。

## MCP 服务器（供人工智能）

本目录也可作为只读 MCP 服务器查询（stdio、JSON-RPC、Python ≥ 3.11、零依赖），让任何助手询问图书而不编造标题或 DOI：每个回答都逐字来自 [`catalog.json`](catalog.json)。

可用工具：

- `buscar_libros` — 在标题、作者、主题、系列、id 或 DOI 中自由文本搜索，不区分重音和大小写。
- `listar_por_tema` — 某一确切主题的图书，并附可用主题。
- `listar_por_serie` — 某一确切系列的图书，并附可用系列。
- `detalle_libro` — 按 DOI、标题或 id 查看一本书的完整详情。
- `estadisticas_catalogo` — 总数、有 DOI 的图书、页数、作者及按主题、系列和状态的分布。

### 从本仓库运行

```bash
PYTHONPATH=src python3 -m lucas_mateo_books_catalog
```

### MCP 配置示例

当软件包发布到 PyPI 时（尚未发布），MCP 客户端中的配置将是：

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

在此之前，从本仓库的本地副本：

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

MCP 注册表条目草稿在 [`server.json`](server.json)，名称为 `cloud.lucasmateo/lucas-mateo-books-catalog`；尚未发布到 PyPI 或注册表。MIT 许可证涵盖本目录、其元数据和服务器；所链接图书在 Zenodo 保留各自许可证。

## 铁律、DOI 模板与本地搜索

本目录遵循 **Lucas Mateo Tabares Franco** 的家庭铁律：没有证据就没有完成（图书和文章计数及 MCP 服务器在每次更改时以 CI 中的 `tests/` 测试核查）；不知道时先询问再编造（未核实的 DOI 标为 [por verificar]，不作为已核实进入）；错误先在更正中承认；已更正的不再重复，因为它当天就成为测试；文件中永不放秘密。作者始终完整：Lucas Mateo Tabares Franco。目录和元数据为 MIT 许可证；每部作品在 Zenodo 保留自己的许可证。

每本进入或更正的图书或文章都使用这一固定模板：

```text
Título: [exacto, contrastado título contra título en Zenodo]
Autores: [completos, sin abreviar a Lucas Mateo Tabares Franco]
DOI: [10.5281/zenodo.NNNNNNNN, resuelto y re-leído | [por verificar]]
Grupo: [libro o artículo] · Tema principal: [uno solo, cultivo primero]
Conteos: [README, JSON y CSV actualizados en el mismo commit y sumando]
Prueba: [tests/ en verde en CI antes de declarar el corte]
```

**本地语义搜索（建议、可选）：**想按含义而非仅按词搜索的人，可在自己的机器上用 turbovec 对 `catalog.json` 和 `articulos.json` 构建自己的本地索引。索引是个人工件：不上传到本仓库或任何服务，更不上传基于私人材料构建的索引。公开目录仍是来源；本地索引只是加快找到要引用的正确 DOI。

## 🔀 工作流程

这三张图展示目录如何组织、人或人工智能如何使用它，以及如何验证 README、JSON、CSV 和 MCP 服务器永不讲述不同的故事。

### 1. 架构

单一数据源供给所有输出。每本书在 Zenodo 有其 DOI；本仓库保存元数据，并以四种不得不一致的格式提供。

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

### 2. 分步工作流程与使用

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

### 3. 验证与质量

没有任何输出单独手工更正：如果某处对不上，就更正来源，并一起重新生成 README、JSON 和 CSV。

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

*结尾（修订 2026-12-13）：活跃，由家庭维护。使用：按主题或标题搜索，并始终引用所选作品的 DOI。本 README 中没有密钥、令牌或私人数据；秘密位于仓库之外、安全的保险库中。作者：Lucas Mateo Tabares Franco。*

<!-- donaciones-lucas-mateo -->
## 支持本项目

本项目在其许可证下免费且开源，并将保持如此。如果它对您有用，您想支持 Lucas Mateo Tabares Franco 的工作，可以自愿捐赠。捐赠不是使用的要求，不购买功能或支持，也不改变许可证。

- **Binance Pay ID（Binance UID）：** `73300140`

<details>
<summary>加密货币捐赠</summary>

- **USDT（BEP20 / BNB Smart Chain 网络）：** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin 网络）：** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 网络；最低存款 >0.99 TRX）：** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

请仅使用每种资产标明的网络；通过其他网络发送可能导致资金损失。
</details>
