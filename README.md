<p align="center">
  <img src="assets/readme/portada.svg" width="100%" alt="Astrolabio, agente de trading autónomo para MEXC. El limbo del astrolabio lleva los 40 activos de la cartera: Bitcoin en dorado, pronosticado por Ridge, y los otros 39 en cian, pronosticados por una red LSTM.">
</p>

<p align="center">
  <a href="https://github.com/ianalexga15-hash/astrolabio/actions/workflows/ci.yml"><img src="https://github.com/ianalexga15-hash/astrolabio/actions/workflows/ci.yml/badge.svg" height="28" alt="Estado del CI"></a>
  <a href="#pruebas"><img src="assets/readme/insignia_pruebas.svg" height="28" alt="715 pruebas"></a>
  <a href="#los-40-activos"><img src="assets/readme/insignia_activos.svg" height="28" alt="40 activos"></a>
  <a href="#ridge-por-dentro-el-modelo-de-bitcoin"><img src="assets/readme/insignia_btc.svg" height="28" alt="Bitcoin: Ridge"></a>
  <a href="#lstm-por-dentro-el-modelo-de-los-otros-39"><img src="assets/readme/insignia_cartera.svg" height="28" alt="Los otros 39: LSTM"></a>
  <a href="#entrenamiento-en-gpu-colab-t4"><img src="assets/readme/insignia_t4.svg" height="28" alt="GPU Tesla T4"></a>
  <br>
  <a href="#tecnologías-y-versiones"><img src="assets/readme/insignia_python.svg" height="28" alt="Python 3.13"></a>
  <a href="#tecnologías-y-versiones"><img src="assets/readme/insignia_fastapi.svg" height="28" alt="FastAPI 0.162"></a>
  <a href="#el-panel"><img src="assets/readme/insignia_react.svg" height="28" alt="React 19 y TypeScript"></a>
  <a href="#el-llm-local"><img src="assets/readme/insignia_ollama.svg" height="28" alt="LLM local con Ollama"></a>
  <a href="#dos-carteras-paper-y-real"><img src="assets/readme/insignia_mexc.svg" height="28" alt="MEXC Spot: Paper y Real"></a>
</p>

# Astrolabio

**Agente de IA que opera solo una cartera de 40 activos de MEXC.** Pronostica cuánto rendirá mañana cada activo con dos modelos propios (**Ridge** para Bitcoin y una red **LSTM** para los otros 39), pide a un LLM local una propuesta explicada, la somete a un motor de riesgo con reglas fijas y, si la aprueba, vigila el libro de órdenes cada segundo para entrar y salir.

Opera en dos carteras: **Paper**, con 50,000 USDT virtuales y precios reales de MEXC, y **Real**, que repite en la cuenta Spot de MEXC lo que Paper ejecuta, con dinero real y topes en USDT. La Real arranca apagada y solo se enciende escribiendo la confirmación en el panel.

En ejecución no usa IA en la nube ni servicios de pago: los modelos corren en NumPy, el LLM corre en la laptop con Ollama y los límites son deterministas. Como corre en la laptop, no opera mientras esté apagada.

> **El mercado cayó 15.1 %. Astrolabio, 0.47 %.** Del 4 al 26 de noviembre de 2026, con 50,000 USDT virtuales y precios reales de MEXC, la cartera Paper terminó en 49,765.88 USDT mientras comprar y mantener sus mismos 40 activos perdía 15.1 %. Su peor caída fue de 0.48 %; la de la canasta, de 17.1 %. *Observado en Paper; no promete resultados futuros.* [Por qué cayó tan poco](#por-qué-cayó-tan-poco), sin adornos.

| Resultados | Modelos | Operación | Proyecto |
| --- | --- | --- | --- |
| [Astrolabio en números](#astrolabio-en-números)<br>[Qué hace y qué lo hace único](#qué-hace-y-qué-lo-hace-único)<br>[Resultados en vivo](#resultados-en-vivo)<br>[Comparación con y sin LLM](#comparación-con-y-sin-llm)<br>[Análisis final](#análisis-final)<br>[Límites conocidos](#límites-conocidos)<br>[Preguntas y respuestas](#preguntas-y-respuestas) | [Ridge y LSTM: cuál y por qué](#los-dos-modelos-ridge-para-bitcoin-y-lstm-para-los-otros-39)<br>[Ridge por dentro](#ridge-por-dentro-el-modelo-de-bitcoin)<br>[LSTM por dentro](#lstm-por-dentro-el-modelo-de-los-otros-39)<br>[y = m·x + b, capas, grado y sesgo](#redes-neuronales-y--mx--b-capas-grado-y-sesgo)<br>[Cómo aprenden](#cómo-aprenden-los-modelos)<br>[Datos y prueba final](#datos-partición-y-prueba-final)<br>[GPU T4](#entrenamiento-en-gpu-colab-t4)<br>[Investigación en CPU](#modelos-de-investigación-cpu) | [Los 40 activos](#los-40-activos)<br>[Indicadores](#indicadores)<br>[Cómo decide](#cómo-decide)<br>[El motor de riesgo](#el-motor-de-riesgo)<br>[La máquina del tiempo](#la-máquina-del-tiempo)<br>[Cuánto compra y cuándo vende](#cuánto-compra-y-cuándo-vende)<br>[El reflejo, cada segundo](#el-reflejo-cada-segundo)<br>[Paper y Real](#dos-carteras-paper-y-real) | [Instalación y uso](#instalación-y-uso)<br>[El panel](#el-panel)<br>[Arquitectura](#arquitectura)<br>[Seguridad](#seguridad)<br>[Pruebas](#pruebas)<br>[Cómo cumple la rúbrica](#cómo-cumple-la-rúbrica)<br>[Versiones y avances](#versiones-y-avances)<br>[Glosario](#glosario) y [estructura](#estructura) |

> [!NOTE]
> Cada resultado lleva su etiqueta. **Propuesto**: idea que todavía no se mide. **Simulado**: medido con historia, con comisiones y deslizamiento. **Validado**: medido una sola vez en la prueba final (TE), con el sistema congelado. **Observado**: medido en el bot en marcha, con precios reales y dinero virtual.

## Astrolabio en números

| 40 | 1 s | 2 | 10,000 |
| :-: | :-: | :-: | :-: |
| activos: 32 criptomonedas y 8 tokens de oro, divisas, índices y acciones | entre un barrido y otro del libro de órdenes de toda la cartera | modelos en operación: Ridge para Bitcoin y LSTM para los otros 39 | futuros de 60 días simulados antes de autorizar cada compra |

| 2.4 ms | 75 | 715 | 682 s y 258 s |
| :-: | :-: | :-: | :-: |
| tarda el reflejo en revisar los 40 activos | propuestas de compra vetadas en vivo por reglas fijas | pruebas automáticas: 652 de Python y 63 del panel | de entrenamiento en una GPU Tesla T4: Bitcoin y la cartera |

Los números de la operación tienen dos cortes: **26 de noviembre**, el de la presentación del proyecto, y **2 de diciembre**, la última vela decidida antes de esta versión.

| Operación en vivo (observado) | 26 de noviembre | 2 de diciembre |
| --- | --: | --: |
| Patrimonio de Paper, de 50,000 USDT virtuales | 49,765.88 | 49,765.88 |
| Rendimiento de Paper | −0.47 % | −0.47 % |
| Comprar y mantener los mismos 40 activos | −15.1 % | −16.4 % |
| Caída máxima de Paper y de la canasta | 0.48 % y 17.1 % | 0.48 % y 17.1 % |
| Operaciones cerradas y ganadoras | 14 y 1 | 14 y 1 |
| Resultado neto de las operaciones cerradas | −248.26 USDT | −248.26 USDT |
| Órdenes ejecutadas y compras que expiraron | 28 y 6 | 28 y 6 |
| Propuestas de compra vetadas | 62 | 75 |
| Decisiones registradas, en vivo y en replays | 77,649 | 77,889 |
| Órdenes guardadas, en vivo y en replays | 8,588 | 8,588 |
| Órdenes reales enviadas a MEXC | 0 | 0 |

<details>
<summary><b>Todas las cifras del proyecto</b>: datos, modelos, decisión, operación e ingeniería</summary>

| Área | Qué se cuenta | Cifra |
| --- | --- | --: |
| Datos | Velas diarias auditadas de los 40 activos actuales | 71,359 |
| Datos | Velas diarias con las que se entrenó, validó y probó Bitcoin, del 2019-03-21 al 2026-11-12 | 2,794 |
| Datos | Serie más larga: MX, desde el 2018-07-13 | 3,037 |
| Datos | Ejemplos de la cartera: entrenamiento, validación y prueba sin abrir | 50,076, 16,440 y 16,520 |
| Datos | Ejemplos de Bitcoin: entrenamiento, validación y prueba | 1,927, 413 y 414 |
| Modelos | Candidatos distintos comparados para Bitcoin, sin contar el pronóstico cero | 26 |
| Modelos | Redes MLP y LSTM de Bitcoin entrenadas en la T4 | 24 |
| Modelos | Reglas de compra simuladas en validación para Bitcoin: 10 candidatos × 5 umbrales × 2 filtros | 100 |
| Modelos | Parámetros de Ridge y de las tres LSTM | 21 y 1,179 |
| Modelos | Error (RMSE) de Ridge en validación, frente a 0.0236735 del pronóstico cero | 0.0234659 |
| Modelos | Error (RMSE) de la LSTM en validación, frente a 0.0516681 del pronóstico cero | 0.0516053 |
| Decisión | Decisiones en vivo del 4 de noviembre al 2 de diciembre | 1,043 |
| Decisión | Días de mercado decididos | 26 |
| Decisión | Señales de los modelos | 109 |
| Decisión | Propuestas de compra del LLM | 95 |
| Decisión | Vetos de la máquina del tiempo y por posición ya abierta | 70 y 5 |
| Decisión | Compras autorizadas, ejecutadas y expiradas | 20, 14 y 6 |
| Decisión | Respuestas del LLM local, siempre con 2 herramientas consultadas | 1,043 |
| Decisión | Tiempo medio y mínimo de respuesta del LLM | 12.4 s y 5.7 s |
| Operación | Capital invertido a la vez, como máximo | 1,727.94 USDT (3.5 %) |
| Operación | Compra media, mínima y máxima | 131.46, 74.09 y 389.99 USDT |
| Operación | Duración media de una operación | 179.5 h |
| Operación | Factor de beneficio de las 14 operaciones | 0.048 |
| Operación | Barridos del radar hasta el corte del 26 de noviembre, desde su último arranque | 23,388 |
| Operación | Capturas del observatorio de calidad, acumuladas | 591,966 |
| Operación | Descuadres entre órdenes y cuentas | 0 |
| Ingeniería | Pruebas automáticas, más 17 verificaciones | 715 |
| Ingeniería | Líneas de Python y de TypeScript y CSS, sin contar las vacías | 11,538 y 5,272 |
| Ingeniería | Rutas de la API y tablas en SQLite | 40 y 17 |
| Ingeniería | Vistas del panel | 11 |
| Ingeniería | Corridas en vivo y replays guardados | 50 y 204 |

</details>

## Qué hace y qué lo hace único

Es un agente que trabaja solo: vigila, decide y opera con reglas que nadie se salta, ni el modelo ni el LLM.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 34, "rankSpacing": 42}}}%%
flowchart TB
    subgraph DIA["Una vez al día, al cerrar la vela"]
        direction LR
        A["MEXC<br/>velas, libro y comisión"]:::dato --> B["Indicadores<br/>solo con velas cerradas"]:::dato
        B --> C["Ridge: Bitcoin<br/>LSTM: los otros 39"]:::modelo
        C --> D["LLM local con Ollama<br/>propone con su porqué"]:::modelo
    end
    subgraph REGLAS["Reglas fijas, sin IA"]
        direction LR
        E["Motor de riesgo y<br/>máquina del tiempo"]:::riesgo -- "veto" --> F["Registro<br/>con su motivo"]:::dato
    end
    subgraph SEG["Cada segundo"]
        direction LR
        G["Paper<br/>el reflejo compra y vende"]:::opera -- "repite con topes" --> H["Real<br/>cuenta Spot de MEXC"]:::opera
    end
    DIA -- "propuesta" --> REGLAS
    REGLAS -- "aprobada" --> SEG
    style DIA fill:none,stroke:#7d90a6,stroke-dasharray:4 4
    style REGLAS fill:none,stroke:#7d90a6,stroke-dasharray:4 4
    style SEG fill:none,stroke:#7d90a6,stroke-dasharray:4 4
    classDef dato fill:#0f1b2b,stroke:#7d90a6,color:#e8eef5
    classDef modelo fill:#0f1b2b,stroke:#5fc9dc,color:#e8eef5
    classDef riesgo fill:#1d1a10,stroke:#e5be72,color:#f6e7c4
    classDef opera fill:#10231f,stroke:#5fc9dc,color:#e8eef5
```

| Ingrediente | Qué significa | Con números |
| --- | --- | --- |
| **Máquina del tiempo** | Antes de cada compra simula 10,000 futuros de 60 días con la historia reciente del activo. Si en promedio pierde, no compra. | En el replay de la cartera en VA bajó la caída máxima de 4.68 % a 2.45 % (simulado). En vivo vetó 70 compras (observado). |
| **El riesgo decide** | El LLM solo propone. Reglas fijas aprueban o rechazan, y nadie puede cambiarlas en caliente. | 75 de 95 propuestas de compra vetadas en vivo, 79 % (observado). |
| **Reflejo de un segundo** | Stops, objetivos y compras armadas se revisan con el libro de órdenes en vivo. | Los 40 activos en 2.4 ms (observado). |
| **Una prueba final, una vez** | La prueba final (TE) de Bitcoin se abrió una sola vez, y ningún cambio entra sin una regla escrita antes. | La cartera entrenada en T4 ganó más en VA, pero cayó más: no se activó. |

**La receta:** el modelo pronostica, el LLM propone, el riesgo decide, la máquina del tiempo verifica y el reflejo ejecuta.

## Resultados en vivo

*Observado en Paper: precios reales de MEXC y 50,000 USDT virtuales, repartidos en 40 cupos de 1,250.*

<p align="center">
  <img src="assets/readme/patrimonio.svg" width="100%" alt="Patrimonio de Astrolabio frente a comprar y mantener sus 40 activos, base 100, del 4 de noviembre al 2 de diciembre de 2026. Astrolabio queda en 99.5 y la canasta en 83.8.">
</p>

| Medida | Astrolabio | Comprar y mantener |
| --- | --: | --: |
| Rendimiento del 4 al 26 de noviembre | **−0.47 %** | −15.1 % |
| Rendimiento del 4 de noviembre al 2 de diciembre | **−0.47 %** | −16.4 % |
| Caída máxima | **0.48 %** | 17.1 % |
| Del 13 de noviembre al 2 de diciembre, con todos los controles de hoy | **−0.20 %** | −11.7 % |

La canasta es comprar y mantener los mismos 40 activos con cupos iguales. En los tres primeros renglones descuenta costos; el −11.7 % del último es el cambio de ese mismo índice entre las dos fechas. El −0.20 % viene de stops de posiciones que ya estaban abiertas el 13 de noviembre.

### Por qué cayó tan poco

La ventaja no fue adivinar el precio: fue **cuánto arriesgó y cuándo no entró**.

1. **Tamaño por riesgo.** Cada compra arriesga 2 % de su cupo: 25 de 1,250 USDT, que son 0.05 % de la cartera. Nunca tuvo más de 1,727.94 USDT invertidos a la vez (3.5 % del capital, en 13 posiciones). Aunque los 40 activos tocaran su stop el mismo día, la pérdida de diseño sería de 1,000 USDT: 2 %.
2. **Stops que sí cierran.** 13 de las 14 operaciones salieron por stop, con una pérdida media de 20.05 USDT, menos que los 25 previstos.
3. **Vetos.** De 95 propuestas de compra, 75 se rechazaron. Entre ellas, 12 de Bitcoin, que del 13 de noviembre al 2 de diciembre bajó de 68,315.62 a 58,934.37 USDT (−13.7 %).

> [!IMPORTANT]
> **La lectura honesta.** Sobre los 1,840.42 USDT que sí invirtió en sus 14 compras perdió 248.26, un 13.5 %: parecido a la canasta. Elegir activos no le dio ventaja; arriesgar poco y quedarse en efectivo, sí. Además, las 14 compras se ejecutaron entre el 6 y el 12 de noviembre, antes de que entraran la máquina del tiempo (12 de noviembre) y el filtro SMA 20 (13 de noviembre). Con todos los controles de hoy hubo 79 propuestas: 70 vetos de la máquina del tiempo, 3 porque ya había posición y 6 autorizadas que expiraron porque el precio seguía bajo su SMA 20. Ninguna se compró, así que la configuración completa todavía no tiene operaciones propias que medir.

<p align="center">
  <img src="assets/readme/embudo.svg" width="100%" alt="Embudo de Paper en vivo: 1,043 decisiones, 109 señales, 95 propuestas de compra, 20 autorizadas, 14 ejecutadas y 1 cerrada con ganancia.">
</p>

<details>
<summary><b>Las 14 operaciones, una por una</b></summary>

Fechas de noviembre de 2026, en UTC. El resultado está en USDT y descuenta comisiones y deslizamiento.

| # | Activo | Compra (UTC) | Precio | Venta (UTC) | Precio | Salida | Cambio | Días | Resultado |
| --: | --- | --- | --: | --- | --: | --- | --: | --: | --: |
| 1 | BTC | 11-06 04:05 | 75,785.33 | 11-13 00:31 | 71,073.42 | stop | −6.2 % | 6.9 | −24.43 |
| 2 | ENA | 11-06 04:06 | 0.16343 | 11-14 07:28 | 0.12806 | stop | −21.6 % | 8.1 | −21.16 |
| 3 | NEAR | 11-06 04:07 | 3.6792 | 11-14 20:54 | 2.9165 | stop | −20.7 % | 8.7 | −21.24 |
| 4 | FIL | 11-06 04:08 | 0.8063 | 11-14 07:28 | 0.6804 | stop | −15.6 % | 8.1 | −20.70 |
| 5 | ETHFI | 11-06 04:08 | 0.56908 | 11-14 16:21 | 0.50356 | stop | −11.5 % | 8.5 | −14.46 |
| 6 | ZANO | 11-06 04:09 | 4.7561 | 11-09 23:30 | 3.6752 | stop | −22.7 % | 3.8 | −25.63 |
| 7 | STRK | 11-06 04:10 | 0.04021 | 11-22 02:09 | 0.02824 | stop | −29.8 % | 15.9 | −22.08 |
| 8 | TIA | 11-06 04:10 | 0.42089 | 11-14 20:51 | 0.34009 | stop | −19.2 % | 8.7 | −18.43 |
| 9 | FET | 11-06 04:10 | 0.14697 | 11-14 21:14 | 0.12234 | stop | −16.8 % | 8.7 | −20.15 |
| 10 | UNI | 11-06 04:10 | 6.9565 | 11-13 03:13 | 5.8511 | stop | −15.9 % | 7.0 | −21.89 |
| 11 | DASH | 11-06 04:11 | 45.0125 | 11-12 13:08 | 40.6896 | stop | −9.6 % | 6.4 | −14.14 |
| 12 | ZANO | 11-10 13:40 | 3.7205 | 11-18 13:05 | 4.2071 | objetivo | +13.1 % | 8.0 | +12.45 |
| 13 | ZEC | 11-11 13:38 | 977.02 | 11-14 20:36 | 831.5543 | stop | −14.9 % | 3.3 | −13.71 |
| 14 | PEPE | 11-12 05:47 | 0.00000457 | 11-14 21:18 | 0.0000037 | stop | −19.0 % | 2.6 | −22.69 |
| | **Total** | | | | | 13 stop, 1 objetivo | | media 7.5 | **−248.26** |

ZANO, la única ganadora, vendió en su objetivo de +13 % con una orden que esperaba en el libro, sin comisión.

</details>

<details>
<summary><b>Las 12 veces que la máquina del tiempo no dejó comprar Bitcoin</b></summary>

Ridge dio señal (pronóstico arriba de 0.05 %) y el LLM propuso comprar. Los 10,000 repasos dijeron que no, y el precio siguió bajando.

| Vela | Pronóstico de Ridge | Llega primero al objetivo | Llega primero al stop | Resultado medio | Cierre de BTC |
| --- | --: | --: | --: | --: | --: |
| 2026-11-13 | +0.221 % | 10 % | 90 % | −0.37 R | 68,315.62 |
| 2026-11-14 | +0.193 % | 11 % | 89 % | −0.42 R | 64,142.08 |
| 2026-11-16 | +0.165 % | 11 % | 89 % | −0.41 R | 64,875.64 |
| 2026-11-18 | +0.270 % | 4 % | 95 % | −0.65 R | 63,071.49 |
| 2026-11-19 | +0.193 % | 5 % | 95 % | −0.65 R | 61,980.45 |
| 2026-11-24 | +0.271 % | 1 % | 98 % | −0.80 R | 59,830.51 |
| 2026-11-25 | +0.061 % | 2 % | 98 % | −0.79 R | 60,454.44 |
| 2026-11-27 | +0.242 % | 2 % | 98 % | −0.79 R | 59,922.62 |
| 2026-11-29 | +0.061 % | 2 % | 98 % | −0.78 R | 60,015.69 |
| 2026-11-30 | +0.191 % | 1 % | 99 % | −0.80 R | 59,607.11 |
| 2026-12-01 | +0.276 % | 1 % | 99 % | −0.80 R | 59,699.69 |
| 2026-12-02 | +0.074 % | 1 % | 99 % | −0.81 R | 58,934.37 |

Compras vetadas por activo: BTC 12, ENA 9, ZEC 8, UNI 7, FIL 6, ETHFI 5, STRK 4, dos en FET, INJ, PEPE y ZANO, y una en cada uno de otros 16 activos.

</details>

<details>
<summary><b>Métricas de riesgo de la serie de patrimonio, y qué significan</b></summary>

| Métrica | Valor | Qué dice |
| --- | --: | --- |
| Factor de beneficio | 0.048 | Ganancias entre pérdidas de las operaciones cerradas. Arriba de 1 gana dinero; aquí, 12.45 contra 260.71 USDT |
| Porcentaje de acierto | 7.1 % | 1 de 14 operaciones cerró con ganancia |
| Sharpe | −6.68 | Rendimiento medio entre su desviación, anualizado con 365 días. Negativo: la serie baja poco, pero casi siempre baja |
| Sortino | −6.53 | Igual que Sharpe, pero solo cuenta los días malos |
| VaR al 95 %, a un día | 0.117 % | En 95 de cada 100 días la pérdida fue menor |
| CVaR al 95 %, a un día | 0.168 % | Pérdida media en el 5 % de días peores |

Con 29 días y 14 operaciones la muestra es chica: son una descripción de lo ocurrido, no una estimación de lo que sigue.

</details>

**Qué días decidió.** 26 de las 29 velas del periodo. No decidió las del 6, 7 y 20 de noviembre: el bot no estaba corriendo al cierre, y una vela perdida solo se usa para revisar stops con su máximo y su mínimo. Por eso la laptop ahora se despierta sola antes de las 00:00 UTC.

## Los dos modelos: Ridge para Bitcoin y LSTM para los otros 39

Cada día el bot hace la misma pregunta: **¿cuánto rendirá este activo mañana?** La contestan dos modelos distintos. Bitcoin usa **Ridge**, una recta con 20 pesos. Los otros 39 usan **tres redes LSTM** que se promedian. No fue una preferencia: en cada caso compitieron las mismas familias (pronóstico cero, regresión lineal, Ridge, MLP y LSTM), con los mismos datos y las mismas fechas, y **se quedó la que tuvo menos error fuera de muestra**.

<p align="center">
  <img src="assets/readme/errores.svg" width="100%" alt="Error de validación de cada candidato. En Bitcoin, Ridge tiene el menor: 0.0234659. En la cartera, solo la familia LSTM queda por debajo del pronóstico cero; el ensamble en operación, con 0.0516053 contra 0.0516681.">
</p>

| | Bitcoin | Los otros 39 activos |
| --- | --- | --- |
| **Modelo en operación** | **Ridge**, α = 1000 | **LSTM**, ensamble de 3 redes de 8 celdas |
| Versión | `t4-2026-11-12` | `dev-cartera-2025-09-17-40` |
| Qué entra | Los últimos 20 rendimientos diarios | 20 días × 3 variables: rendimiento, distancia a la SMA 20 y volatilidad de 20 días |
| Qué sale | El rendimiento esperado de mañana | El rendimiento esperado de mañana |
| Capas | Entrada de 20 y una neurona lineal; sin capas ocultas | Una capa recurrente de 8 celdas y una neurona lineal, tres veces |
| Parámetros | **21** | **393** por red, 1,179 en total |
| Ejemplos de entrenamiento | 1,927 | 50,076, de 40 criptomonedas |
| Ejemplos por parámetro | 92 | 127 por red |
| **Error (RMSE) en validación** | **0.0234659** | **0.0516053** |
| Pronóstico cero (la vara a vencer) | 0.0236735 | 0.0516681 |
| Mejora frente al pronóstico cero | **−0.88 %** | **−0.12 %** |
| La mejor de la otra familia | LSTM de 16: 0.0235446 (−0.54 %) | Ridge α = 1000: 0.0519200 (+0.49 %) |
| La mejor MLP | 0.0236243 (−0.21 %) | 0.0517782 (+0.21 %) |
| Dirección acertada en validación | 52.54 % de 413 días | 50.40 % de 16,440 casos |
| Umbral de compra | 0.05 % | 0.4 % |
| Regla en validación (simulado) | +113.39 %, caída 20.47 %, 78 operaciones | +54.00 %, caída 27.02 %, 1,157 operaciones |
| Comprar y mantener, mismo periodo | +102.73 %, caída 28.10 % | +68.41 %, caída 58.41 % |
| Dónde se entrenó | GPU Tesla T4 | CPU; la versión en T4 fue mixta y no se activó |

### Por qué no fue el mismo modelo en los dos

**En Bitcoin ganó lo simple.** Hay 1,927 días para aprender. Ridge tiene 21 parámetros: 92 ejemplos para cada uno. Una LSTM de 16 celdas con indicadores tiene 1,297: ni dos ejemplos por parámetro. Con tan pocos datos, una red memoriza ruido y falla fuera de muestra. Las 20 redes probadas tuvieron más error que Ridge, y 11 de ellas ni siquiera le ganaron a pronosticar cero.

**En la cartera ganó la red chica.** Al juntar 40 activos hay 50,076 ejemplos. Con eso una LSTM de 393 parámetros ya tiene 127 por cada uno y puede leer las tres variables en orden, algo que una recta no hace: la lineal y los dos Ridge quedaron *peor* que pronosticar cero. Y más grande no fue mejor: la MLP de 32 neuronas (16.5 ejemplos por parámetro) tuvo el peor error de todos.

| Modelo | Parámetros | Ejemplos por parámetro en Bitcoin | Ejemplos por parámetro en la cartera |
| --- | --: | --: | --: |
| Lineal o Ridge, 20 rezagos | 21 | **91.8** | no se usó |
| Lineal o Ridge, 60 entradas | 61 | 31.6 | 820.9 |
| LSTM de 8, solo rezagos | 329 | 5.9 | no se usó |
| LSTM de 8, 3 variables | 393 | 4.9 | **127.4** |
| MLP de 16 + 16, solo rezagos | 625 | 3.1 | no se usó |
| LSTM de 16, 3 variables | 1,297 | 1.5 | 38.6 |
| MLP de 16 + 16, 60 entradas | 1,265 | 1.5 | 39.6 |
| MLP de 32 + 32, 60 entradas | 3,041 | 0.6 | 16.5 |

Es la explicación más simple que encaja con los números; no se probó de forma aislada.

**¿Y si se intercambian?** Con la LSTM decidiendo Bitcoin, su mejor regla en validación daba +71.11 % con caída de 33.28 %, contra +113.39 % y 20.47 % de Ridge. Con Ridge decidiendo la cartera, daba +23.47 % con caída de 47.32 %, contra +54.00 % y 27.02 % de la LSTM (simulado).

### Cómo se eligió

1. **Todo definido antes.** Familias, tamaños, semillas, cinco umbrales de compra (0.05, 0.1, 0.2, 0.4 y 0.8 %) y dos filtros (sin filtro y SMA 20), escritos en `research/lab.py` antes de mirar validación.
2. **Dentro de cada red, por error.** Tres configuraciones con la semilla 11; la de menor RMSE en validación se repite con las semillas 11, 22 y 33, y las tres se promedian.
3. **Entre finalistas, por la regla completa.** Cada finalista prueba sus 10 reglas en validación, con 0.10 % de costo por lado y ejecución en la apertura siguiente. Gana el mayor rendimiento neto; en empate, la menor caída.
4. **Las dos varas coinciden.** Ridge en Bitcoin y el ensamble de LSTM en la cartera ganaron por rendimiento neto y, además, tuvieron **el menor error de validación entre los finalistas**.
5. **Se congela.** Pesos, escalado, umbral y filtro se guardan en `models/`. Solo entonces se abrió TE, una vez, y solo para Bitcoin.

> [!IMPORTANT]
> **Lo que esos errores sí dicen y lo que no.** La ventaja sobre el pronóstico cero es pequeña: 0.88 % en Bitcoin y 0.12 % en la cartera, con R² de 0.0102 y 0.0008. Además, la parada temprana de las redes mira la misma validación que las compara, así que su error ahí es algo optimista: aun con esa ayuda no le ganaron a Ridge en Bitcoin, pero en la cartera esa ayuda puede explicar parte del −0.12 %. Y elegir la mejor semilla sería elegir suerte: la semilla 22 sola daba −0.18 %, pero se opera el promedio de las tres. Ningún modelo superó con claridad al pronóstico cero; la ventaja medible está en el riesgo.

<details>
<summary><b>Bitcoin: los 26 candidatos y el pronóstico cero, ordenados por error</b></summary>

Validación de 413 días, del 2024-08-08 al 2025-09-24. «Frente a cero» compara su RMSE con el del pronóstico cero: negativo es mejor. R² se mide contra la media de validación.

| # | Candidato | Variables | Parámetros | RMSE en VA | Frente a cero | MAE | Dirección | R² |
| --: | --- | --- | --: | --: | --: | --: | --: | --: |
| 1 | **Ridge α = 1000** | solo rezagos | 21 | **0.0234659** | −0.88 % | 0.01649 | 52.54 % | +0.0102 |
| 2 | Ridge α = 100 | solo rezagos | 21 | 0.0234797 | −0.82 % | 0.01654 | 53.27 % | +0.0091 |
| 3 | Lineal (α = 0) | solo rezagos | 21 | 0.0234863 | −0.79 % | 0.01656 | 52.54 % | +0.0085 |
| 4 | Ridge α = 1000 | rezagos e indicadores | 61 | 0.0234952 | −0.75 % | 0.01648 | 52.30 % | +0.0078 |
| 5 | LSTM de 16, lr 0.001, semilla 33 | rezagos e indicadores | 1,297 | 0.0235446 | −0.54 % | 0.01660 | 51.57 % | +0.0036 |
| 6 | Ridge α = 100 | rezagos e indicadores | 61 | 0.0235603 | −0.48 % | 0.01654 | 51.33 % | +0.0023 |
| 7 | LSTM de 16, lr 0.001, semilla 11 | solo rezagos | 1,169 | 0.0235918 | −0.34 % | 0.01655 | 53.27 % | −0.0004 |
| 8 | LSTM de 16, lr 0.0003, semilla 11 | solo rezagos | 1,169 | 0.0235925 | −0.34 % | 0.01654 | 52.54 % | −0.0005 |
| 9 | LSTM de 16, lr 0.001, semilla 33 | solo rezagos | 1,169 | 0.0236041 | −0.29 % | 0.01659 | 52.06 % | −0.0014 |
| 10 | LSTM de 8, lr 0.001, semilla 11 | solo rezagos | 329 | 0.0236111 | −0.26 % | 0.01659 | 53.03 % | −0.0020 |
| 11 | MLP de 16, lr 0.001, semilla 22 | solo rezagos | 625 | 0.0236243 | −0.21 % | 0.01666 | 53.75 % | −0.0032 |
| 12 | LSTM de 16, lr 0.001, semilla 11 | rezagos e indicadores | 1,297 | 0.0236386 | −0.15 % | 0.01668 | 51.57 % | −0.0044 |
| 13 | LSTM de 16, lr 0.001, semilla 22 | solo rezagos | 1,169 | 0.0236451 | −0.12 % | 0.01659 | 50.85 % | −0.0049 |
| 14 | LSTM de 16, lr 0.0003, semilla 11 | rezagos e indicadores | 1,297 | 0.0236474 | −0.11 % | 0.01670 | 51.09 % | −0.0051 |
| 15 | **Pronóstico cero** | ninguna | 0 | **0.0236735** | referencia | 0.01655 | no aplica | −0.0073 |
| 16 | LSTM de 16, lr 0.001, semilla 22 | rezagos e indicadores | 1,297 | 0.0236752 | +0.01 % | 0.01672 | 47.22 % | −0.0075 |
| 17 | LSTM de 8, lr 0.001, semilla 11 | rezagos e indicadores | 393 | 0.0237742 | +0.43 % | 0.01689 | 50.12 % | −0.0159 |
| 18 | MLP de 32, lr 0.0003, semilla 11 | rezagos e indicadores | 3,041 | 0.0237807 | +0.45 % | 0.01701 | 52.30 % | −0.0165 |
| 19 | MLP de 32, lr 0.001, semilla 11 | rezagos e indicadores | 3,041 | 0.0237939 | +0.51 % | 0.01705 | 52.78 % | −0.0176 |
| 20 | Lineal (α = 0) | rezagos e indicadores | 61 | 0.0238405 | +0.71 % | 0.01679 | 52.54 % | −0.0216 |
| 21 | MLP de 16, lr 0.001, semilla 11 | solo rezagos | 625 | 0.0238839 | +0.89 % | 0.01693 | 51.09 % | −0.0253 |
| 22 | MLP de 16, lr 0.001, semilla 11 | rezagos e indicadores | 1,265 | 0.0238844 | +0.89 % | 0.01704 | 50.61 % | −0.0254 |
| 23 | MLP de 16, lr 0.001, semilla 33 | solo rezagos | 625 | 0.0238974 | +0.95 % | 0.01687 | 51.33 % | −0.0265 |
| 24 | MLP de 32, lr 0.0003, semilla 11 | solo rezagos | 1,761 | 0.0239477 | +1.16 % | 0.01708 | 54.00 % | −0.0308 |
| 25 | MLP de 32, lr 0.001, semilla 11 | solo rezagos | 1,761 | 0.0239701 | +1.25 % | 0.01710 | 54.24 % | −0.0327 |
| 26 | MLP de 32, lr 0.0003, semilla 33 | rezagos e indicadores | 3,041 | 0.0239968 | +1.37 % | 0.01711 | 53.27 % | −0.0350 |
| 27 | MLP de 32, lr 0.0003, semilla 22 | rezagos e indicadores | 3,041 | 0.0241678 | +2.09 % | 0.01751 | 47.70 % | −0.0499 |

</details>

<details>
<summary><b>La cartera: los 14 candidatos y el pronóstico cero, ordenados por error</b></summary>

Validación de 16,440 casos de 40 criptomonedas, del 2024-08-03 al 2025-09-17. Todos usan rezagos e indicadores.

| # | Candidato | Variables | Parámetros | RMSE en VA | Frente a cero | MAE | Dirección | R² |
| --: | --- | --- | --: | --: | --: | --: | --: | --: |
| 1 | LSTM de 8, lr 0.001, semilla 22 | rezagos e indicadores | 393 | 0.0515738 | −0.18 % | 0.03575 | 50.26 % | +0.0021 |
| 2 | **Ensamble de 3 LSTM de 8 (el activo)** | rezagos e indicadores | 1,179 | **0.0516053** | −0.12 % | 0.03576 | 50.40 % | +0.0008 |
| 3 | LSTM de 8, lr 0.001, semilla 11 | rezagos e indicadores | 393 | 0.0516415 | −0.05 % | 0.03577 | 50.09 % | −0.0006 |
| 4 | LSTM de 16, lr 0.001, semilla 11 | rezagos e indicadores | 1,297 | 0.0516483 | −0.04 % | 0.03570 | 49.80 % | −0.0008 |
| 5 | LSTM de 16, lr 0.0003, semilla 11 | rezagos e indicadores | 1,297 | 0.0516504 | −0.03 % | 0.03578 | 50.62 % | −0.0009 |
| 6 | LSTM de 8, lr 0.001, semilla 33 | rezagos e indicadores | 393 | 0.0516560 | −0.02 % | 0.03582 | 49.96 % | −0.0011 |
| 7 | **Pronóstico cero** | ninguna | 0 | **0.0516681** | referencia | 0.03566 | no aplica | −0.0016 |
| 8 | MLP de 16, lr 0.001, semilla 11 | rezagos e indicadores | 1,265 | 0.0517782 | +0.21 % | 0.03588 | 50.95 % | −0.0059 |
| 9 | Ridge α = 1000 | rezagos e indicadores | 61 | 0.0519200 | +0.49 % | 0.03604 | 49.73 % | −0.0114 |
| 10 | Ridge α = 100 | rezagos e indicadores | 61 | 0.0519722 | +0.59 % | 0.03608 | 49.80 % | −0.0134 |
| 11 | Lineal (α = 0) | rezagos e indicadores | 61 | 0.0519872 | +0.62 % | 0.03609 | 49.77 % | −0.0140 |
| 12 | MLP de 16, lr 0.001, semilla 33 | rezagos e indicadores | 1,265 | 0.0521931 | +1.02 % | 0.03633 | 48.97 % | −0.0221 |
| 13 | MLP de 16, lr 0.001, semilla 22 | rezagos e indicadores | 1,265 | 0.0521938 | +1.02 % | 0.03632 | 48.93 % | −0.0221 |
| 14 | MLP de 32, lr 0.001, semilla 11 | rezagos e indicadores | 3,041 | 0.0523568 | +1.33 % | 0.03657 | 49.39 % | −0.0285 |
| 15 | MLP de 32, lr 0.0003, semilla 11 | rezagos e indicadores | 3,041 | 0.0525737 | +1.75 % | 0.03676 | 48.79 % | −0.0370 |

</details>

<details>
<summary><b>La mejor regla de cada finalista en validación</b>, con comisiones (simulado)</summary>

**Bitcoin.** Capital de 100,000 USDT y 0.10 % por lado. «Ridge» aparece como lineal con su α.

| Candidato | Variables | Umbral | Filtro | Rendimiento neto | Caída máxima | Operaciones | Ganadoras | Costos |
| --- | --- | --: | --- | --: | --: | --: | --: | --: |
| **Lineal alpha=1000** | solo rezagos | 0.05 % | ninguno | **+113.39 %** | 20.47 % | 78 | 60.3 % | 24,895 |
| Lineal alpha=100 | solo rezagos | 0.05 % | ninguno | +102.15 % | 21.36 % | 93 | 59.1 % | 29,093 |
| Lineal alpha=0 | solo rezagos | 0.05 % | ninguno | +90.39 % | 21.36 % | 93 | 60.2 % | 28,068 |
| LSTM ensamble de 3 semillas, 16 neuronas | solo rezagos | 0.05 % | ninguno | +71.11 % | 33.28 % | 44 | 56.8 % | 12,363 |
| MLP ensamble de 3 semillas, 16 neuronas | solo rezagos | 0.2 % | ninguno | +69.70 % | 15.50 % | 121 | 55.4 % | 32,032 |
| Lineal alpha=1000 | rezagos e indicadores | 0.1 % | ninguno | +64.99 % | 19.24 % | 98 | 56.1 % | 28,159 |
| LSTM ensamble de 3 semillas, 16 neuronas | rezagos e indicadores | 0.1 % | ninguno | +55.74 % | 26.55 % | 38 | 44.7 % | 10,932 |
| MLP ensamble de 3 semillas, 32 neuronas | rezagos e indicadores | 0.2 % | ninguno | +55.72 % | 12.15 % | 89 | 55.1 % | 23,889 |
| Lineal alpha=100 | rezagos e indicadores | 0.2 % | ninguno | +54.58 % | 19.15 % | 89 | 61.8 % | 24,589 |
| Lineal alpha=0 | rezagos e indicadores | 0.2 % | ninguno | +30.53 % | 28.70 % | 93 | 54.8 % | 23,509 |

Comprar y mantener en el mismo periodo: +102.73 %, caída máxima 28.10 %.

**La cartera.** Capital de 50,000 USDT en cupos iguales y 0.10 % por lado.

| Candidato | Variables | Umbral | Filtro | Rendimiento neto | Caída máxima | Operaciones | Ganadoras | Costos |
| --- | --- | --: | --- | --: | --: | --: | --: | --: |
| **LSTM ensamble de 3 semillas, 8 neuronas** | rezagos e indicadores | 0.4 % | ninguno | **+54.00 %** | 27.02 % | 1,157 | 52.9 % | 3,641 |
| MLP ensamble de 3 semillas, 16 neuronas | rezagos e indicadores | 0.4 % | ninguno | +36.88 % | 23.76 % | 3,027 | 49.1 % | 8,818 |
| Lineal alpha=1000 | rezagos e indicadores | 0.05 % | ninguno | +23.47 % | 47.32 % | 3,800 | 50.8 % | 10,890 |
| Lineal alpha=0 | rezagos e indicadores | 0.1 % | ninguno | +23.17 % | 47.50 % | 3,945 | 51.7 % | 11,139 |
| Lineal alpha=100 | rezagos e indicadores | 0.1 % | ninguno | +20.75 % | 46.73 % | 3,925 | 51.3 % | 10,968 |

Comprar y mantener en el mismo periodo: +68.41 %, caída máxima 58.41 %. La LSTM rindió menos que la canasta, pero cayó menos de la mitad.

</details>

### Cómo le fue a la LSTM en cada activo

<p align="center">
  <img src="assets/readme/por_activo.svg" width="100%" alt="Diferencia de error de la LSTM frente al pronóstico cero en cada uno de los 40 activos con los que se entrenó: mejora en 20 y empeora en 20.">
</p>

En validación la LSTM tuvo menos error que el pronóstico cero en **20 de los 40** activos con los que se entrenó (13 de los 30 que siguen en la cartera), ganó dinero en 28, le ganó a comprar y mantener en 21 y acertó la dirección más de la mitad de las veces en 25 (simulado).

<details>
<summary><b>Los 40 activos, uno por uno, en validación</b></summary>

| Activo | RMSE | RMSE cero | Diferencia | Dirección | Regla | Comprar y mantener | Caída de la regla | Operaciones | Ganadoras |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| XLM (ya no está) | 0.05972 | 0.06081 | −1.80 % | 52.5 % | +400.0 % | +300.8 % | 40.3 % | 20 | 35 % |
| XRP | 0.04956 | 0.05030 | −1.48 % | 51.6 % | +411.5 % | +440.8 % | 26.1 % | 18 | 56 % |
| DOGE | 0.05171 | 0.05212 | −0.79 % | 51.7 % | +166.1 % | +141.3 % | 39.5 % | 28 | 54 % |
| SUI | 0.06076 | 0.06115 | −0.63 % | 53.5 % | +302.3 % | +463.4 % | 37.4 % | 39 | 62 % |
| ETH | 0.03882 | 0.03906 | −0.61 % | 50.4 % | +67.8 % | +50.2 % | 18.6 % | 18 | 56 % |
| BONK (ya no está) | 0.06996 | 0.07036 | −0.56 % | 51.0 % | +180.7 % | +7.6 % | 40.6 % | 55 | 58 % |
| TAO | 0.05761 | 0.05790 | −0.51 % | 46.5 % | −1.5 % | +30.7 % | 71.7 % | 42 | 43 % |
| PENDLE | 0.05977 | 0.05996 | −0.32 % | 50.4 % | +19.5 % | +66.7 % | 41.1 % | 48 | 58 % |
| ETHFI | 0.07206 | 0.07228 | −0.30 % | 48.8 % | +7.3 % | −12.9 % | 47.7 % | 58 | 50 % |
| QNT (ya no está) | 0.04702 | 0.04715 | −0.27 % | 52.9 % | +37.3 % | +50.5 % | 27.8 % | 21 | 48 % |
| ADA | 0.05923 | 0.05936 | −0.22 % | 51.6 % | +100.5 % | +141.6 % | 46.4 % | 23 | 52 % |
| PEPE | 0.06524 | 0.06537 | −0.20 % | 47.2 % | +9.0 % | +18.4 % | 61.0 % | 46 | 57 % |
| SOL | 0.04406 | 0.04414 | −0.20 % | 51.0 % | +11.2 % | +54.7 % | 26.3 % | 22 | 64 % |
| ENA | 0.07737 | 0.07751 | −0.19 % | 50.1 % | +159.9 % | +98.5 % | 45.6 % | 63 | 57 % |
| BDX (ya no está) | 0.03169 | 0.03174 | −0.17 % | 50.9 % | +20.0 % | +151.8 % | 9.0 % | 4 | 50 % |
| ZIG (ya no está) | 0.05057 | 0.05063 | −0.12 % | 51.8 % | +78.5 % | −9.8 % | 25.9 % | 35 | 57 % |
| DOT | 0.04455 | 0.04459 | −0.10 % | 45.7 % | +93.8 % | −17.1 % | 21.4 % | 19 | 53 % |
| BTC | 0.02411 | 0.02413 | −0.10 % | 51.8 % | +17.9 % | +89.5 % | 7.5 % | 4 | 75 % |
| GRAM (ya no está) | 0.03813 | 0.03814 | −0.02 % | 53.9 % | +29.1 % | −49.1 % | 27.8 % | 22 | 68 % |
| DASH (ya no está) | 0.04186 | 0.04186 | −0.01 % | 50.7 % | +47.2 % | −2.9 % | 36.5 % | 17 | 47 % |
| LINK (ya no está) | 0.05201 | 0.05200 | +0.01 % | 47.7 % | +43.1 % | +96.5 % | 48.4 % | 33 | 58 % |
| MX | 0.02447 | 0.02447 | +0.04 % | 51.1 % | +5.0 % | −28.4 % | 12.7 % | 5 | 60 % |
| UNI | 0.05559 | 0.05556 | +0.06 % | 54.0 % | +45.6 % | +40.6 % | 37.2 % | 32 | 47 % |
| XMR (ya no está) | 0.03320 | 0.03317 | +0.08 % | 52.1 % | +26.7 % | +101.2 % | 21.0 % | 9 | 89 % |
| SHIB | 0.04527 | 0.04519 | +0.16 % | 50.0 % | −0.3 % | −10.3 % | 26.2 % | 20 | 50 % |
| FET | 0.05622 | 0.05612 | +0.17 % | 50.2 % | −0.8 % | −39.8 % | 41.2 % | 44 | 52 % |
| CAKE | 0.05589 | 0.05578 | +0.20 % | 50.4 % | −59.6 % | +48.0 % | 66.8 % | 26 | 31 % |
| ZANO | 0.05398 | 0.05387 | +0.20 % | 49.9 % | +3.1 % | +345.9 % | 59.8 % | 29 | 55 % |
| STRK | 0.05665 | 0.05651 | +0.24 % | 49.0 % | −7.4 % | −66.9 % | 47.5 % | 48 | 58 % |
| ATOM | 0.04477 | 0.04466 | +0.26 % | 48.8 % | +36.9 % | −15.4 % | 25.2 % | 23 | 52 % |
| TIA | 0.06245 | 0.06225 | +0.31 % | 49.0 % | −48.0 % | −68.1 % | 65.9 % | 56 | 52 % |
| FIL | 0.04537 | 0.04523 | +0.32 % | 51.2 % | +18.8 % | −34.1 % | 47.4 % | 22 | 41 % |
| BNB | 0.02504 | 0.02496 | +0.32 % | 51.6 % | −11.9 % | +75.8 % | 16.3 % | 7 | 29 % |
| INJ | 0.05644 | 0.05625 | +0.33 % | 50.0 % | +7.9 % | −30.5 % | 36.2 % | 44 | 57 % |
| LTC | 0.04158 | 0.04142 | +0.39 % | 50.5 % | −14.0 % | +76.4 % | 45.2 % | 22 | 41 % |
| NEAR | 0.05091 | 0.05068 | +0.46 % | 49.5 % | −18.0 % | −41.3 % | 33.8 % | 35 | 46 % |
| ARB (ya no está) | 0.05582 | 0.05554 | +0.50 % | 49.1 % | +79.3 % | −18.2 % | 34.1 % | 42 | 67 % |
| BCH | 0.04016 | 0.03996 | +0.51 % | 52.0 % | −38.2 % | +56.6 % | 44.7 % | 20 | 35 % |
| ZEC | 0.05062 | 0.05037 | +0.51 % | 46.7 % | −28.8 % | +57.1 % | 52.9 % | 32 | 50 % |
| TRX | 0.05546 | 0.05506 | +0.72 % | 49.1 % | −37.1 % | +176.5 % | 50.1 % | 6 | 50 % |

</details>

## Ridge por dentro: el modelo de Bitcoin

<p align="center">
  <img src="assets/readme/dos_modelos.svg" width="100%" alt="Los dos modelos por dentro. A la izquierda, Ridge: 20 entradas, una neurona lineal y 21 parámetros. A la derecha, tres LSTM de 8 celdas que se promedian: 1,179 parámetros.">
</p>

Ridge es una regresión lineal con freno: multiplica cada uno de los últimos 20 rendimientos por un peso, los suma y calcula el rendimiento esperado de mañana.

**1. Escala cada rendimiento** con la media y la desviación del entrenamiento (0.193 % y 3.519 % por día):

```math
z_i = \frac{r_i - 0.0019341804}{0.0351879285}
```

**2. Suma los 20 productos y regresa a la escala del rendimiento:**

```math
\hat y = 0.0018560615 + 0.0352560111\left(\sum_{i=1}^{20} w_i\, z_i + b\right), \qquad b = -0.000018965
```

**3. Decide la señal:** hay señal de compra si $`\hat y > 0.0005`$ (0.05 %), es decir, si $`\sum w_i z_i + b > -0.03846`$.

<p align="center">
  <img src="assets/readme/pesos_ridge.svg" width="100%" alt="Los 20 pesos de Ridge, del día más antiguo al de hoy. El más grande es el de hoy: −0.0454.">
</p>

- **El peso más grande es el de hoy, y es negativo:** −0.0454. Si Bitcoin sube hoy una desviación (3.52 %), el pronóstico de mañana baja 0.16 puntos porcentuales. El modelo aprendió una reversión de un día.
- **Los que más empujan hacia arriba** son los de hace 3 días (+0.0321), ayer (+0.0258) y hace 12 días (+0.0250).
- **Nace con sesgo alcista.** Con 20 días exactamente promedio pronostica +0.186 %, que ya pasa el umbral. En validación predijo alza en 351 de 413 días (85 %) y dio señal en 322 (78 %). Por eso los filtros y el riesgo importan tanto como el modelo.
- **Rango de sus pronósticos en validación:** de −0.69 % a +0.93 %, con media de +0.185 %.

**Qué hace α = 1000.** Ridge busca los pesos que minimizan el error más una multa por pesos grandes:

```math
\min_{w,\,b}\ \sum_{t=1}^{1927}\Big(\tilde y_t - b - \sum_{i=1}^{20} w_i z_{t,i}\Big)^2 + \alpha \sum_{i=1}^{20} w_i^2
\qquad\Longrightarrow\qquad
w = \left(Z_c^\top Z_c + \alpha I\right)^{-1} Z_c^\top \tilde y
```

Aquí $`\tilde y`$ es el rendimiento del día siguiente ya estandarizado con el entrenamiento, y $`Z_c`$ son las entradas escaladas y centradas. La ordenada al origen no se multa. Con la fórmula cerrada no hace falta descender por gradiente: se resuelve un sistema de 20 × 20.

| α | RMSE en validación | Tamaño del vector de pesos | Peso de hoy | Mejor regla (simulado) |
| --: | --: | --: | --: | --: |
| 0, mínimos cuadrados | 0.0234863 | 0.1200 | −0.0687 | +90.39 %, caída 21.36 % |
| 100 | 0.0234797 | 0.1140 | −0.0654 | +102.15 %, caída 21.36 % |
| **1000** | **0.0234659** | **0.0789** | **−0.0454** | **+113.39 %, caída 20.47 %** |

Con α = 1000 los pesos quedan en 66 % de los de mínimos cuadrados, casi exactamente $`n/(n+\alpha) = 1927/2927 = 0.658`$, que es lo que se espera con entradas escaladas y poco correlacionadas. Cambia menos con cada muestra y por eso generaliza mejor.

<details>
<summary><b>El pronóstico del 26 de noviembre, paso a paso con los 20 pesos</b></summary>

| i | Día | Rendimiento rᵢ | zᵢ | Peso wᵢ | Aporte wᵢ·zᵢ |
| --: | --- | --: | --: | --: | --: |
| 1 | 2026-11-07 | +0.03 % | −0.046 | −0.010732 | +0.00049 |
| 2 | 2026-11-08 | −1.35 % | −0.438 | −0.003208 | +0.00141 |
| 3 | 2026-11-09 | +0.67 % | +0.136 | −0.015131 | −0.00206 |
| 4 | 2026-11-10 | −2.07 % | −0.643 | +0.011331 | −0.00728 |
| 5 | 2026-11-11 | +0.30 % | +0.029 | −0.000461 | −0.00001 |
| 6 | 2026-11-12 | −3.43 % | −1.031 | +0.011336 | −0.01168 |
| 7 | 2026-11-13 | −4.41 % | −1.308 | +0.007883 | −0.01031 |
| 8 | 2026-11-14 | −6.11 % | −1.791 | +0.024973 | −0.04473 |
| 9 | 2026-11-15 | +1.89 % | +0.481 | +0.003967 | +0.00191 |
| 10 | 2026-11-16 | −0.73 % | −0.262 | −0.002069 | +0.00054 |
| 11 | 2026-11-17 | +0.10 % | −0.026 | +0.010076 | −0.00026 |
| 12 | 2026-11-18 | −2.88 % | −0.873 | +0.010641 | −0.00929 |
| 13 | 2026-11-19 | −1.73 % | −0.547 | −0.028763 | +0.01572 |
| 14 | 2026-11-20 | −4.88 % | −1.442 | −0.005103 | +0.00736 |
| 15 | 2026-11-21 | +2.13 % | +0.551 | +0.006517 | +0.00359 |
| 16 | 2026-11-22 | +1.75 % | +0.444 | +0.005541 | +0.00246 |
| 17 | 2026-11-23 | +0.02 % | −0.050 | +0.032094 | −0.00160 |
| 18 | 2026-11-24 | −2.37 % | −0.727 | −0.000291 | +0.00021 |
| 19 | 2026-11-25 | +1.04 % | +0.241 | +0.025834 | +0.00624 |
| 20 | 2026-11-26 (hoy) | +0.17 % | −0.006 | −0.045431 | +0.00027 |

La suma de los aportes es −0.047045. Con el sesgo: −0.047045 − 0.000019 = −0.047064. De regreso a la escala del rendimiento:

```math
\hat y = 0.0018560615 + 0.0352560111 \times (-0.047064) = 0.000197 = +0.0197\,\%
```

Queda por debajo de 0.05 %: **mantener**. El pronóstico se recalculó fuera del bot y coincide con el que guardó la base: 0.00019676.

Otros días: +0.0614 % el 25 de noviembre, +0.2421 % el 27, +0.2764 % el 1 de diciembre y +0.0737 % el 2 de diciembre. Los cuatro dieron señal, y los cuatro los vetó la máquina del tiempo.

</details>

**Se puede reproducir.** Los pesos que se entrenaron en la T4 salen iguales en CPU con los mismos datos: la mayor diferencia entre los 20 es 8.7 × 10⁻¹⁸. Los archivos están en [`models/t4-2026-11-12`](models/t4-2026-11-12).

## LSTM por dentro: el modelo de los otros 39

Una LSTM (*long short-term memory*) es una red recurrente: lee los 20 días **en orden** y decide, día por día, qué recordar, qué olvidar y qué sacar. Cada una de sus 8 celdas lleva una memoria $`c_t`$ y una salida $`h_t`$:

```math
\begin{aligned}
i_t &= \sigma\left(x_t W_i + h_{t-1} U_i + b_i\right) && \text{entrada: cuánto de lo nuevo guarda}\\
f_t &= \sigma\left(x_t W_f + h_{t-1} U_f + b_f\right) && \text{olvido: cuánto de lo viejo conserva}\\
o_t &= \sigma\left(x_t W_o + h_{t-1} U_o + b_o\right) && \text{salida: cuánto saca}\\
c_t &= f_t \odot c_{t-1} + i_t \odot \tanh\left(x_t W_c + h_{t-1} U_c + b_c\right) && \text{memoria}\\
h_t &= o_t \odot \tanh\left(c_t\right) && \text{salida del día}
\end{aligned}
```

Después del día 20, una neurona lineal convierte las 8 salidas en el rendimiento esperado. Se hace con tres redes, entrenadas con las semillas 11, 22 y 33, y se promedia:

```math
\hat y = 0.0024299034 + 0.0613468856 \cdot \frac{1}{3}\sum_{s \in \{11,\,22,\,33\}} \left(h^{(s)}_{20}\, v^{(s)} + d^{(s)}\right)
```

Hay señal de compra si $`\hat y > 0.004`$ (0.4 %).

| Variable de entrada | Fórmula | Media en entrenamiento | Desviación |
| --- | --- | --: | --: |
| Rendimiento del día | cierre ÷ cierre anterior − 1 | 0.25 % | 6.27 % |
| Distancia a la SMA 20 | cierre ÷ SMA 20 − 1 | 1.23 % | 16.08 % |
| Volatilidad de 20 días | desviación de 20 rendimientos | 5.14 % | 3.93 % |

**De dónde salen 393 parámetros.** Cada compuerta (entrada, olvido, salida y candidato de memoria) recibe 3 variables y 8 salidas anteriores, más un sesgo:

```math
\underbrace{4 \times \left[\,8 \times (3 + 8) + 8\,\right]}_{\text{capa LSTM: } 384} + \underbrace{8 + 1}_{\text{neurona de salida: } 9} = 393 \qquad\qquad 3 \times 393 = 1{,}179
```

**Por qué tres semillas.** Cada red empieza con pesos al azar y termina en un lugar un poco distinto. Promediarlas (*bagging* de redes) baja la varianza:

| Red | RMSE en validación | Frente a cero |
| --- | --: | --: |
| Semilla 11 | 0.0516415 | −0.05 % |
| Semilla 22 | 0.0515738 | −0.18 % |
| Semilla 33 | 0.0516560 | −0.02 % |
| **Promedio de las tres, el que opera** | **0.0516053** | **−0.12 %** |

**Cómo corre en vivo.** `bot/model.py` repite las ecuaciones de Keras en NumPy: no hace falta GPU ni TensorFlow para operar, y cada pronóstico tarda milisegundos. Al cargar revisa versión, variables, escalador y pesos, y hace una prueba de humo; si algo no cuadra, ese activo queda en pausa.

> [!NOTE]
> La LSTM activa se entrenó en CPU con las 40 criptomonedas originales y es de desarrollo (así lo marca su contrato). Diez de ellas ya salieron de la cartera; RUNE, WLD y los 8 tokens de otros mercados entraron después y se operan sin validación propia. Su versión [entrenada en T4](#la-cartera-en-t4) sí usó los 40 activos actuales.

## Redes neuronales: y = m·x + b, capas, grado y sesgo

**Una neurona es una recta.** $`y = m \cdot x + b`$ multiplica la entrada por un peso $`m`$ y suma un sesgo $`b`$. Con 20 entradas hay 20 pesos: eso es exactamente Ridge. Una red junta muchas neuronas en capas y mete una función no lineal (activación) entre una y otra.

| Pieza | En Bitcoin (Ridge) | En la MLP candidata | En la LSTM de la cartera |
| --- | --- | --- | --- |
| Capa de entrada | 20 rendimientos | 20 rendimientos, o 60 con indicadores | 20 días × 3 variables |
| Capas ocultas | Ninguna | 2 de 16 o 32 neuronas con ReLU | 1 recurrente de 8 celdas, con sigmoide y tanh |
| Capa de salida | 1 neurona lineal | 1 neurona lineal | 1 neurona lineal |
| Parámetros | 20 pesos + 1 sesgo = 21 | 625, 1,265, 1,761 o 3,041 | 393 por red |
| Lee los días en orden | No, cada día tiene su peso | No | Sí, con memoria |

**Cómo se cuentan los parámetros de una capa densa:** entradas × neuronas + neuronas. La MLP de 16 con 20 entradas: (20 × 16 + 16) + (16 × 16 + 16) + (16 + 1) = 336 + 272 + 17 = **625**.

**¿De qué grado es?** El modelo de Bitcoin es de **grado 1**: cada entrada se multiplica por su peso, sin cuadrados ni productos entre días. La LSTM no tiene grado polinomial: es no lineal por sus compuertas. En Bitcoin los modelos no lineales no ganaron fuera de muestra.

**«Sesgo» quiere decir tres cosas distintas:**

| Sesgo | Qué es | En Astrolabio |
| --- | --- | --- |
| **b, la ordenada al origen** | Lo que se suma al final de la recta | En Bitcoin, −0.00002 en la escala interna: casi cero |
| **Sesgo contra varianza** | Un modelo muy simple se equivoca siempre un poco (sesgo); uno muy complejo cambia mucho con los datos (varianza) | Ridge con α = 1000 acepta algo de sesgo a cambio de menos varianza |
| **Sesgo de anticipación** | Usar datos que en ese momento no existían | Se evita con partición por fecha, variables solo del pasado, velas cerradas y ejecución en la apertura siguiente |

También hay **sesgo de supervivencia**: los activos se eligieron por el volumen de hoy, así que cualquier evaluación del pasado sale optimista.

<p align="center">
  <img src="assets/readme/sesgo_varianza.svg" width="100%" alt="Error cuadrático medio y varianza de 13 modelos de Bitcoin. Ridge con α = 1000 baja la varianza a la mitad de la regresión lineal y también su error.">
</p>

Se midió reentrenando cada modelo con muestras distintas: 12 veces los clásicos, con *bootstrap* de bloques de 20 días, y 3 semillas las redes. Pasar de mínimos cuadrados a Ridge α = 1000 bajó la varianza de 8.22 a 4.40 (× 10⁻⁶) y el error de 5.608 a 5.550 (× 10⁻⁴).

<details>
<summary><b>La tabla completa de sesgo y varianza</b></summary>

El error total es sesgo² + ruido + varianza. Con datos reales el sesgo² y el ruido no se pueden separar, así que van juntos.

| Modelo | Táctica | MSE en VA (× 10⁻⁴) | Varianza (× 10⁻⁶) | Sesgo² + ruido (× 10⁻⁴) | Reentrenos |
| --- | --- | --: | --: | --: | --: |
| MLP grande + Dropout 0.3 | Regularización | 5.536 | 2.15 | 5.515 | 3 |
| **Ridge L2 α = 1000** | Regularización | **5.550** | **4.40** | 5.506 | 12 |
| PCA 5 componentes + lineal | Selección de características (PCA) | 5.552 | 4.47 | 5.508 | 12 |
| Lasso L1 | Regularización | 5.556 | 4.04 | 5.516 | 12 |
| MLP pequeña | Referencia de red | 5.569 | 7.37 | 5.496 | 3 |
| LSTM | Red recurrente | 5.576 | 0.67 | 5.569 | 3 |
| MLP grande (más capas y neuronas) | Aumentar complejidad | 5.578 | 6.06 | 5.517 | 3 |
| Bagging: Random Forest | Bagging | 5.583 | 2.22 | 5.561 | 12 |
| Ridge L2 α = 100 | Regularización | 5.596 | 7.58 | 5.521 | 12 |
| Base: regresión lineal | Referencia | 5.608 | 8.22 | 5.526 | 12 |
| MLP grande + L2 | Regularización | 5.627 | 7.11 | 5.556 | 3 |
| Boosting: gradiente | Boosting | 5.641 | 6.50 | 5.576 | 12 |
| Agregar más datos (referencia con solo 50% de TR) | Agregar más datos | 5.825 | 11.91 | 5.705 | 12 |

La MLP grande con *dropout* quedó un poco abajo de Ridge, pero es un diagnóstico con 3 semillas, no un candidato: no se probó con las reglas de compra.

</details>

## Cómo aprenden los modelos

**Ridge** se resuelve con una fórmula. **Las redes** aprenden a prueba y error: pronostican, miden su error, calculan con retropropagación cuánto influyó cada peso y lo corrigen un poco; Adam decide el tamaño de cada corrección.

```mermaid
flowchart LR
    A["Lote de ejemplos<br/>20 días cada uno"]:::dato --> B["Pronóstico ŷ"]:::modelo
    B --> C["Error cuadrático<br/>(ŷ − y)²"]:::riesgo
    C --> D["Retropropagación<br/>culpa de cada peso"]:::modelo
    D --> E["Adam corrige<br/>los pesos"]:::modelo
    E --> B
    E --> F{"¿La validación<br/>sigue mejorando?"}:::riesgo
    F -- "sí" --> A
    F -- "no, 25 u 8 épocas" --> G["Se queda con los<br/>mejores pesos"]:::dato
    classDef dato fill:#0f1b2b,stroke:#7d90a6,color:#e8eef5
    classDef modelo fill:#0f1b2b,stroke:#5fc9dc,color:#e8eef5
    classDef riesgo fill:#1d1a10,stroke:#e5be72,color:#f6e7c4
```

| Ajuste | Redes de Bitcoin (T4) | Redes de la cartera |
| --- | --- | --- |
| Objetivo | Rendimiento del día siguiente, estandarizado con el entrenamiento | Igual |
| Función de error | Error cuadrático medio (MSE) | Igual |
| Optimizador | Adam, tasa de 0.001 o 0.0003 | Igual |
| Tamaño de lote | 64 | 256 |
| Épocas máximas | 300 | 60 |
| Parada temprana | 25 épocas sin mejorar en validación, y regresa a los mejores pesos | 8 épocas |
| Semillas | 11, 22 y 33 | 11, 22 y 33 |
| Configuraciones de la MLP | 16, 32 y 32 neuronas; tasa 0.001, 0.001 y 0.0003 | Igual |
| Configuraciones de la LSTM | 8, 16 y 16 celdas; tasa 0.001, 0.001 y 0.0003 | Igual |
| Protección | Se detiene si la pérdida deja de ser un número | Igual |
| Tiempo | 682 s por 24 redes y todo el diagnóstico | De 11 a 45 s por red en CPU |

Las métricas que se comparan, todas en la escala original del rendimiento:

```math
\text{RMSE} = \sqrt{\tfrac{1}{n}\sum (\hat y - y)^2}
\qquad
\text{MAE} = \tfrac{1}{n}\sum |\hat y - y|
\qquad
R^2 = 1 - \frac{\sum (\hat y - y)^2}{\sum (y - \bar y)^2}
```

La dirección acertada es el porcentaje de días en que el pronóstico y el rendimiento tienen el mismo signo. El **pronóstico cero** («mañana no se mueve») es la vara mínima: en rendimientos diarios es muy difícil de vencer.

### Del modelo ganador a la orden

| Paso | Qué pasa |
| --- | --- |
| 1. Se congela | Se guardan sus pesos, su escalado y su umbral en `models/`, con una huella SHA-256 de los datos |
| 2. Se carga | El bot lo lee al arrancar, revisa que esté completo y lo corre en NumPy, sin GPU |
| 3. Entradas | A las 00:00 UTC arma los 20 días con velas cerradas |
| 4. Pronostica | Calcula $`\hat y`$ en milisegundos |
| 5. Decide | Hay señal si supera el umbral; el LLM propone y el riesgo decide |
| 6. Opera | Paper ejecuta, la Real repite y el reflejo vigila cada segundo |

El modelo no se reentrena solo. Uno nuevo entra solo si en validación gana más sin caer más, o cae menos sin ganar menos, con la regla escrita antes. Si el resultado es mixto, queda como evidencia: así pasó con la cartera entrenada en la T4.

## Datos, partición y prueba final

Los datos son velas diarias públicas de MEXC. Cada serie se audita antes de usarse: duplicadas, desordenadas, huecos, velas con otro corte diario y precios incoherentes. Se conserva el tramo continuo más largo y **no se rellena ningún día**. En Bitcoin el tramo limpio empieza el 2019-03-21: se retiraron 302 velas con otro corte diario y 209 fuera del tramo continuo más largo.

El objetivo es el rendimiento del día siguiente, $`y_t = P_{t+1}/P_t - 1`$. Cada ejemplo son 20 días seguidos que terminan en $`t`$.

<p align="center">
  <img src="assets/readme/particion.svg" width="100%" alt="Partición de los datos por fecha en entrenamiento (70 %), validación (15 %) y prueba (15 %), para Bitcoin y para la cartera.">
</p>

| Conjunto | Para qué sirve | Bitcoin | La cartera |
| --- | --- | --- | --- |
| **TR**, entrenamiento (70 %) | Aprender los pesos | 1,927 días: 2019-04-30 a 2024-08-07 | 50,076 ejemplos: 2018-08-22 a 2024-08-02 |
| **VA**, validación (15 %) | Elegir modelo, umbral y filtro | 413 días: 2024-08-08 a 2025-09-24 | 16,440 ejemplos: 2024-08-03 a 2025-09-17 |
| **TE**, prueba (15 %) | Medir una sola vez, al final | 414 días: 2025-09-25 a 2026-11-12 | 16,520 ejemplos: 2025-09-18 a 2026-11-04, **sin abrir** |

La división es por fecha, nunca al azar: con series de tiempo, mezclar días sería dejar que el modelo viera el futuro. El escalado se calcula solo con TR.

**Prueba final de Bitcoin (validado, una sola apertura, 414 días):**

| | Ridge con su regla | Comprar y mantener |
| --- | --: | --: |
| Rendimiento | **−34.6 %** | −34.8 % |
| Caída máxima | **48.5 %** | 53.0 % |
| Operaciones | 77, con 49.4 % ganadoras | una sola compra |
| Costos pagados, de 100,000 USDT | 10,893 USDT | los de esa compra |
| Error (RMSE) y dirección acertada | 0.023058 y 46.4 % | no aplica |

El pronóstico cero tuvo en TE un RMSE de 0.022901, menor que el del modelo. En dinero, casi el mismo rendimiento que comprar y mantener y menos caída: como pronóstico no superó ni al cero ni al mercado; como gestión del riesgo, cayó menos. Esta prueba mide el modelo con su regla de validación, sin la máquina del tiempo ni los límites del bot.

<details>
<summary><b>Validación con ventanas expansivas</b>: tres mediciones dentro del entrenamiento</summary>

Cada ventana entrena con todo lo anterior y se mide en los 385 días siguientes. Sirve para ver si un modelo gana siempre o solo en una época.

| Ventana | Entrena con | Evalúa | Cero | Lineal | MLP | LSTM | Mejor |
| --- | --: | --- | --: | --: | --: | --: | --- |
| 1 | 772 días | 2021-06-10 a 2022-06-29 | **0.036644** | 0.037575 | 0.038272 | 0.037055 | pronóstico cero |
| 2 | 1,157 días | 2022-06-30 a 2023-07-19 | **0.027172** | 0.027649 | 0.028090 | 0.027307 | pronóstico cero |
| 3 | 1,542 días | 2023-07-20 a 2024-08-07 | 0.025459 | 0.025354 | **0.025267** | 0.025477 | MLP |

El pronóstico cero ganó en dos de las tres. Por eso no se afirma que los modelos le ganen con claridad.

</details>

## Entrenamiento en GPU (Colab T4)

Una red aprende multiplicando matrices millones de veces. Una CPU hace pocas multiplicaciones a la vez; una GPU, miles.

| NVIDIA Tesla T4 | |
| --- | --: |
| Núcleos CUDA, para cálculo en paralelo | 2,560 |
| Núcleos Tensor, hechos para redes neuronales | 320 |
| Memoria | 16 GB |
| Consumo máximo | 70 W |

| Corrida | Bitcoin | La cartera |
| --- | --- | --- |
| Fecha (UTC) | 2026-11-13, de 05:52:25 a 06:03:47 | 2026-11-27, de 05:49:06 a 05:53:24 |
| Duración | **682 s** | **258 s** |
| Qué entrenó | 24 redes MLP y LSTM, más referencias, ventanas y diagnóstico | 12 redes MLP y LSTM con los 40 activos actuales, más referencias |
| Segundos por red | De 8.2 a 31.2; 323 en total | De 13.9 a 18.4; 191 en total (en CPU, la cartera activa: de 10.9 a 44.9; 320) |
| Memoria pico de la GPU | 67.4 MB | 87.0 MB |
| Entorno | Python 3.13.16, TensorFlow 2.21.0, Keras 3.13.2 | Igual, con NVIDIA-SMI 580.82.07 y CUDA 13.0 |
| TE | Abierta una vez | Sin abrir |
| Evidencia | [`evidencia_t4.json`](models/t4-2026-11-12/evidencia_t4.json) | [`evidencia_t4.json`](models/t4-cartera-2025-09-17-40/evidencia_t4.json) y [`nvidia_smi.txt`](models/t4-cartera-2025-09-17-40/nvidia_smi.txt) |

**Para operar no hace falta GPU:** el modelo ya entrenado corre en la laptop, en NumPy, en milisegundos.

**Bitcoin, hecho el 2026-11-13:** el notebook corrió una sola vez en una Tesla T4 y abrió TE una sola vez (`apertura_te.json`: 1 apertura, sin contaminar). No lo vuelvas a correr: sería una segunda apertura de TE. Los pasos quedan como referencia:

1. En Google Colab, *Archivo > Subir notebook* y elige `notebooks/Astrolabio_Modelo_BTC.ipynb`. Ya pide GPU T4.
2. *Ejecutar todo*. Si no hay T4, se detiene antes de entrenar.
3. Si Colab no puede descargar de MEXC, se detiene antes de entrenar y sin abrir TE. Sube `data/raw/BTCUSDT_1d.csv` en el panel *Archivos* con el nombre `BTCUSDT_1d.csv` y vuelve a *Ejecutar todo*. Ese archivo llega a la vela del 2026-11-04.
4. Descarga `resultados_t4.zip`: trae `experimentos.csv`, `predicciones_TE.csv`, `prediccion_futura.csv`, `simulacion.csv`, datos, bitácora, evidencia de T4 y la carpeta del modelo.
5. Copia la carpeta `t4-AAAA-MM-DD` a `models/` y escribe su nombre en `models/ACTIVO.txt`. Reinicia el bot: pestaña Sistema, **Apagar Astrolabio**, y ábrelo otra vez con el acceso del escritorio.

**TE se abre una sola vez.** Si reejecutas y cambia algo, el notebook lo declara contaminado. `models/dev-cpu-*` se entrenó en CPU para integrar el sistema: es de desarrollo. El modelo final de BTC es `t4-2026-11-12`.

### La cartera en T4

**Hecho el 2026-11-27:** `notebooks/Astrolabio_Modelo_Cartera.ipynb` entrenó el modelo conjunto de la cartera en una Tesla T4 en 258 s. Sigue el protocolo de `research\entrenar_cartera.py`, con el código común en `research/cartera.py`: mismas variables, redes e hiperparámetros, regla elegida con VA simulando la cartera completa y los mismos cortes de fecha que el modelo activo. **No abre TE.**

El elegido fue un ensamble de 3 LSTM de 16 celdas (1,297 parámetros cada una, umbral 0.1 %), con RMSE de 0.0518390 frente a 0.0518482 del pronóstico cero. Se entrenó con los 40 activos de hoy: 39,285 ejemplos de entrenamiento, 13,947 de validación y 16,527 de prueba, sin abrir.

Solo se escribe en `models/CARTERA.txt` si sube el rendimiento sin subir la caída máxima, o baja la caída sin bajar el rendimiento. Resultado en VA, del 2024-08-02 al 2025-09-16, con el agente completo (simulado):

| Modelo de la cartera | Rendimiento | Caída máxima | Operaciones | Sharpe |
| --- | --: | --: | --: | --: |
| **Activo, en CPU** | +1.28 % | **1.69 %** | 509 | **0.55** |
| T4 | **+1.54 %** | 2.70 % | 873 | 0.46 |

Rindió más, pero con más caída: es mixto, así que no se activó. La regla se había escrito antes de ver el resultado.

<details>
<summary><b>Cómo repetir la comparación y regenerar los notebooks</b></summary>

1. En Colab, *Archivo > Subir notebook* y elige `notebooks/Astrolabio_Modelo_Cartera.ipynb`. Ya pide GPU T4 y se detiene si no la hay.
2. *Ejecutar todo*. Baja `data/cartera/` y `config/universo.json` de este repositorio, fijados a un commit, así que entrena exactamente con los datos del proyecto.
3. Descarga `resultados_cartera_t4.zip` y copia su carpeta `t4-cartera-…` a `models/`.
4. Compara antes de activarlo, con la misma configuración:

```bash
.venv\Scripts\python research\replay.py --decisor regla --cartera --dias 5000
.venv\Scripts\python research\replay.py --decisor regla --cartera --dias 5000 --modelo-cartera t4-cartera-2025-09-17-40
```

`research\construir_notebook_cartera.py` regenera el notebook. Para probarlo sin GPU, con cuatro activos y dos épocas: `NB_PRUEBA=1` y `NB_DATOS` con la carpeta del proyecto.

Si cambias el entrenamiento, regenera el notebook de Bitcoin con `research\construir_notebook.py`: copia los módulos de `bot/` y `research/` para que el notebook y el agente usen el mismo código. `research\probar_notebook.py` lo ejecuta completo con datos sintéticos y sin GPU, sin abrir el TE real. En esta laptop, Control de aplicaciones bloquea un binario de scikit-learn 1.9.1 y la prueba se detiene en el diagnóstico de sesgo y varianza, después de la celda de TE sintético; en Colab no pasa.

El modelo de la cartera en CPU se entrena con:

```bash
.venv\Scripts\python research\entrenar_cartera.py
```

</details>

## Los 40 activos

La cartera reparte los 50,000 USDT virtuales en **40 cupos de 1,250**. Cada activo tiene su propia cuenta, su modelo y su corrida: si uno falla, los otros 39 siguen. Todo se compra y se vende contra USDT, que vale cerca de un dólar.

| Tipo | Cuántos | Activos | Modelo |
| --- | --: | --- | --- |
| Bitcoin | 1 | BTC | **Ridge** |
| Criptomonedas | 31 | ETH, SOL, XRP, ENA, BNB, DOGE, INJ, TRX, ZEC, ADA, BCH, LTC, NEAR, MX, RUNE, FIL, ETHFI, PEPE, DOT, CAKE, TAO, WLD, ATOM, SUI, ZANO, PENDLE, SHIB, STRK, TIA, FET y UNI | **LSTM** |
| Oro | 1 | XAUT, de Tether | **LSTM** |
| Divisas | 2 | Euro y real brasileño | **LSTM** |
| Índices | 2 | S&P 500 y Nasdaq-100, con ETF tokenizados de Ondo | **LSTM** |
| Acciones | 3 | Apple, Meta y Microsoft, tokenizadas | **LSTM** |

| Historia | Comisión al comprar al instante | Spread mediano |
| --- | --- | --- |
| 71,359 velas diarias auditadas; de 430 (S&P 500 y Nasdaq-100) a 3,037 (MX, desde el 2018-07-13) | 0.05 % en 30 pares, 0.08 % en 8 y 0 % en XRP y el euro | De menos de 0.1 pb (oro) a 23.2 pb (PENDLE); máximo permitido, 25 pb |

<details>
<summary><b>Los 40 activos, uno por uno</b>: modelo, historia, spread y comisión</summary>

Un punto base (pb) es 0.01 %. La comisión es la real de MEXC para la cuenta conectada (`config/comisiones.json`). Las velas se cuentan hasta la auditoría de cada activo: 2026-11-04 en las criptomonedas originales, 2026-11-12 en los 8 tokens, 2026-11-18 en RUNE y 2026-11-25 en WLD.

| # | Par | Nombre | Tipo | Modelo | Velas diarias | Desde | Spread mediano | Comisión |
| --: | --- | --- | --- | --- | --: | --- | --: | --: |
| 1 | `BTCUSDT` | Bitcoin | cripto | **Ridge** | 2,786 | 2019-03-21 | 0.3 pb | 0.05 % |
| 2 | `ETHUSDT` | Ethereum | cripto | LSTM | 2,793 | 2019-03-14 | 0.9 pb | 0.05 % |
| 3 | `SOLUSDT` | Solana | cripto | LSTM | 2,311 | 2020-07-08 | 1.1 pb | 0.05 % |
| 4 | `XRPUSDT` | XRP | cripto | LSTM | 2,738 | 2019-05-08 | 3.1 pb | 0 % |
| 5 | `ENAUSDT` | Ethena | cripto | LSTM | 947 | 2024-04-02 | 4.6 pb | 0.05 % |
| 6 | `BNBUSDT` | BNB | cripto | LSTM | 2,736 | 2019-05-10 | 2.6 pb | 0.05 % |
| 7 | `DOGEUSDT` | Dogecoin | cripto | LSTM | 2,883 | 2018-12-14 | 1.3 pb | 0.05 % |
| 8 | `INJUSDT` | Injective | cripto | LSTM | 1,385 | 2023-01-20 | 13.5 pb | 0.05 % |
| 9 | `TRXUSDT` | TRON | cripto | LSTM | 2,843 | 2019-01-23 | 6.3 pb | 0.05 % |
| 10 | `ZECUSDT` | Zcash | cripto | LSTM | 2,693 | 2019-06-22 | 3.4 pb | 0.05 % |
| 11 | `ADAUSDT` | Cardano | cripto | LSTM | 2,687 | 2019-06-28 | 10.5 pb | 0.05 % |
| 12 | `BCHUSDT` | Bitcoin Cash | cripto | LSTM | 2,906 | 2018-11-21 | 3.5 pb | 0.05 % |
| 13 | `LTCUSDT` | Litecoin | cripto | LSTM | 2,996 | 2018-08-23 | 1.8 pb | 0.05 % |
| 14 | `NEARUSDT` | NEAR Protocol | cripto | LSTM | 2,213 | 2020-10-14 | 3.3 pb | 0.05 % |
| 15 | `MXUSDT` | MX Token | cripto | LSTM | 3,037 | 2018-07-13 | 1.9 pb | 0.05 % |
| 16 | `RUNEUSDT` | THORChain | cripto | LSTM | 1,029 | 2024-01-25 | 22.5 pb | 0.05 % |
| 17 | `FILUSDT` | Filecoin | cripto | LSTM | 2,212 | 2020-10-15 | 3.6 pb | 0.05 % |
| 18 | `ETHFIUSDT` | Ether.fi | cripto | LSTM | 962 | 2024-03-18 | 5.2 pb | 0.05 % |
| 19 | `PEPEUSDT` | Pepe | cripto | LSTM | 1,296 | 2023-04-19 | 10.4 pb | 0.05 % |
| 20 | `DOTUSDT` | Polkadot | cripto | LSTM | 2,266 | 2020-08-22 | 6.4 pb | 0.05 % |
| 21 | `CAKEUSDT` | PancakeSwap | cripto | LSTM | 2,111 | 2021-01-24 | 10.2 pb | 0.05 % |
| 22 | `TAOUSDT` | Bittensor | cripto | LSTM | 1,343 | 2023-03-03 | 7.5 pb | 0.05 % |
| 23 | `WLDUSDT` | Worldcoin | cripto | LSTM | 1,221 | 2023-07-24 | 4.1 pb | 0.05 % |
| 24 | `ATOMUSDT` | Cosmos Hub | cripto | LSTM | 2,753 | 2019-04-23 | 6.8 pb | 0.05 % |
| 25 | `SUIUSDT` | Sui | cripto | LSTM | 1,282 | 2023-05-03 | 6.7 pb | 0.05 % |
| 26 | `ZANOUSDT` | Zano | cripto | LSTM | 1,042 | 2023-12-29 | 2.1 pb | 0.08 % |
| 27 | `PENDLEUSDT` | Pendle | cripto | LSTM | 1,906 | 2021-08-17 | 23.2 pb | 0.08 % |
| 28 | `SHIBUSDT` | Shiba Inu | cripto | LSTM | 2,029 | 2021-04-16 | 8.6 pb | 0.05 % |
| 29 | `STRKUSDT` | Starknet | cripto | LSTM | 989 | 2024-02-20 | 4.7 pb | 0.05 % |
| 30 | `TIAUSDT` | Celestia | cripto | LSTM | 1,101 | 2023-10-31 | 20.3 pb | 0.05 % |
| 31 | `FETUSDT` | Fetch.ai | cripto | LSTM | 2,808 | 2019-02-27 | 6.5 pb | 0.05 % |
| 32 | `UNIUSDT` | Uniswap | cripto | LSTM | 2,240 | 2020-09-17 | 13.9 pb | 0.05 % |
| 33 | `GOLD(XAUT)USDT` | Oro, token XAUT | oro | LSTM | 1,296 | 2023-04-27 | 0 pb | 0.05 % |
| 34 | `EURUSDT` | Euro, Unión Europea | divisa | LSTM | 625 | 2025-02-26 | 0.9 pb | 0 % |
| 35 | `BRLUSDT` | Real, Brasil | divisa | LSTM | 606 | 2025-03-17 | 5.7 pb | 0.08 % |
| 36 | `SPYONUSDT` | S&P 500, ETF tokenizado Ondo | índice | LSTM | 430 | 2025-09-09 | 17.2 pb | 0.08 % |
| 37 | `QQQONUSDT` | Nasdaq-100, ETF tokenizado Ondo | índice | LSTM | 430 | 2025-09-09 | 17.6 pb | 0.08 % |
| 38 | `AAPLXUSDT` | Apple, token xStocks | acción | LSTM | 499 | 2025-07-02 | 2.5 pb | 0.08 % |
| 39 | `METAXUSDT` | Meta, token xStocks | acción | LSTM | 498 | 2025-07-03 | 6.4 pb | 0.08 % |
| 40 | `MSFTONUSDT` | Microsoft, token Ondo | acción | LSTM | 431 | 2025-09-08 | 17.2 pb | 0.08 % |

</details>

### Cómo se eligieron

`config/universo.json` guarda los 40 activos y cómo se eligieron, **sin mirar resultados del modelo**. Las criptomonedas se eligieron el 2026-11-05: spot contra USDT, por volumen de 24 horas, sin estables, envueltos, metales, acciones tokenizadas ni apalancados, con al menos 900 días y spread mediano de hasta 25 puntos base. Elegir por el volumen de hoy favorece a los sobrevivientes: cualquier evaluación del pasado sale optimista.

```bash
.venv\Scripts\python scripts\elegir_universo.py
```

BTC usa el modelo de `models/ACTIVO.txt`, entrenado en la T4. Los otros 39 usan el modelo conjunto de `models/CARTERA.txt`, entrenado con todos los activos y evaluado por activo en validación. Un activo sin modelo aprobado queda fuera de la cartera y el panel lo avisa.

**Pares que MEXC retiró.** DASH salió el 2026-11-13. XMR salió el 2026-11-19: desde el 17, MEXC responde «Invalid symbol» y su agente quedaba en pausa. XMR nunca operó, así que en su lugar entró la cripto de mayor volumen de 24 h que cumple la misma regla y que no estaba ni había salido: RUNEUSDT (THORChain), con 1,029 días seguidos, spread mediano de 22.5 pb y comisión de 0.05 %. BDX salió el 2026-11-26 (UTC): desde el 23, MEXC también responde «Invalid symbol». Tampoco operó nunca, y con la misma regla entró WLDUSDT (Worldcoin), con 1,221 días seguidos, spread mediano de 4.1 pb y comisión de 0.05 %. La regla se fijó antes de medir. La cartera sigue en 40 activos de 1,250 USDT, así que el patrimonio total no cambia. El detalle está en «cambios» de `config/universo.json`.

### Acciones, divisas y oro (desde el 2026-11-13)

La cartera no es solo de criptomonedas. MEXC no vende acciones ni divisas, pero sí tokens que siguen su precio y se compran con USDT. Ocho de los 40 activos son de este tipo:

| Par | Qué es | Historia en MEXC | Comisión | Spread fuera / con la bolsa abierta |
| --- | --- | --- | --- | --- |
| `GOLD(XAUT)USDT` | Tether Gold: sigue el precio del oro | 1,296 días, desde 2023-04-27 | 0.05 % | 0.1 / 0.0 pb |
| `EURUSDT` | Euro contra dólar | 625 días, desde 2025-02-26 | 0 % | 0.9 / 0.9 pb |
| `BRLUSDT` | Real brasileño contra dólar | 606 días, desde 2025-03-17 | 0.08 % | 11.4 / 5.7 pb |
| `SPYONUSDT` | ETF SPDR S&P 500 (500 empresas grandes de EE. UU.), de Ondo | 430 días, desde 2025-09-09 | 0.08 % | 8.4 / 17.7 pb |
| `QQQONUSDT` | ETF Invesco QQQ (índice Nasdaq-100), de Ondo | 430 días, desde 2025-09-09 | 0.08 % | 8.7 / 18.8 pb |
| `AAPLXUSDT` | Acción de Apple, xStock de Backed | 499 días, desde 2025-07-02 | 0.08 % | 2.0 / 3.5 pb |
| `METAXUSDT` | Acción de Meta, xStock de Backed | 498 días, desde 2025-07-03 | 0.08 % | 1.6 / 6.6 pb |
| `MSFTONUSDT` | Acción de Microsoft, de Ondo | 431 días, desde 2025-09-08 | 0.08 % | 8.8 / 18.0 pb |

Spread medido el 2026-11-13 a las 13:59 y a las 18:03 UTC, en 6 y 10 lecturas del libro. Comisión real de la cuenta conectada al comprar al instante (`config/comisiones.json`).

<details>
<summary><b>Qué son, cómo se eligieron y qué hicieron en validación</b></summary>

- **xStocks (terminan en X):** los emite Backed en la red Solana. Cada token dice estar respaldado por una acción real que guarda un custodio, y los dividendos se reinvierten en el token.
- **Ondo Global Markets (terminan en ON):** los emite Ondo Finance en Ethereum, con el mismo esquema: una acción o un ETF real detrás de cada token. Un ETF como SPY reúne 500 empresas, así que diversifica más que una sola acción.
- **Oro:** cada token XAUT, de Tether, dice equivaler a una onza troy de oro físico guardado en Suiza.
- **Divisas:** el euro y el real son saldos dentro de MEXC, sin contrato en blockchain. Se compran con USDT, que vale cerca de un dólar, así que su precio es el tipo de cambio.
- **Operan las 24 horas, todos los días, aunque su mercado cierre.** La bolsa de Nueva York abre de lunes a viernes de 9:30 a 16:00 (hora de Nueva York), y las divisas y el oro casi no cotizan el fin de semana. Fuera de ese horario MEXC sigue cotizando el token con menos volumen: el precio puede separarse del real y saltar en la apertura. En los últimos 400 días, el movimiento medio de un sábado o domingo fue de 30 % a 65 % del de un día hábil (observado en el oro, el euro, el real, SPY y Apple).
- **El bot no los trata distinto:** mismas reglas, mismo cupo y mismos controles. El spread máximo de 25 pb y la revisión del libro frenan las compras cuando hay poca liquidez, pero un stop puede activarse en fin de semana con un precio que no es el de la bolsa.

**Cómo se eligieron.** La regla se fijó antes de medir con la bolsa abierta y antes del replay:
- Pares en USDT que MEXC deja operar y que siguen acciones, ETF, divisas u oro.
- Spread mediano de hasta 25 pb y un libro que cubre 1,000 USDT moviendo el precio 25 pb o menos, fuera y dentro del horario de la bolsa. Mil USDT es lo máximo que el bot compra con un cupo.
- Al menos 120 velas diarias seguidas. Un token por subyacente: el de menor spread con la bolsa abierta.
- Un oro y dos divisas por volumen de 24 h, los ETF del S&P 500 y del Nasdaq-100, y tres de las siete grandes de EE. UU. (Apple, Microsoft, Nvidia, Amazon, Alphabet, Meta y Tesla) por menor spread con la bolsa abierta. Nvidia, Amazon y Tesla pasaron con spreads mayores; Alphabet no pasó.
- El peso mexicano no pasó: comprar 1,000 USDT movería su precio más de 1 %.

**Qué salió.** Salieron ZIG, ARB, XLM, GRAM, LINK, QNT y BONK: las criptos de menor volumen de 24 h que nunca operaron en Paper. Las que tienen posición o historial se quedan, así el patrimonio total no cambia. DASH ya había salido porque MEXC lo retiró. La cartera sigue en 40 activos y cada uno en 1,250 USDT.

**Sin validación propia.** El modelo de la cartera se entrenó y se validó solo con criptomonedas: nunca vio una acción, una divisa ni el oro. Los acepta sin errores porque sus variables son relativas (rendimiento, distancia a la SMA20 y volatilidad de 20 días). En su última ventana quedan a menos de 1.3 desviaciones de lo que vio, del lado de la volatilidad baja, como BTC en días tranquilos. Se operan en Paper como extensión, sin validación propia.

**Casi nunca se compran.** Dos filtros los frenan:
- **El umbral del modelo:** pide un pronóstico de +0.4 % para el día siguiente, pensado para la volatilidad de las criptos. En VA el pronóstico más alto del oro fue +0.38 %.
- **La máquina del tiempo:** con la meta de +13 %, el euro, el real y el oro llegan al objetivo en 0 a 1 % de sus repasos de 60 días, así que no se autorizan (observado el 2026-11-13). Las acciones se mueven más: Apple, Meta y Microsoft sí pasaron el repaso ese día.

Con el modelo actual funcionan casi siempre como efectivo.

**En VA no hicieron ninguna operación** (simulado, solo como referencia). Es el replay de la cartera del 2024-08-02 al 2025-09-16, con la regla sin LLM, la máquina del tiempo y la meta de +13 %:

| Cartera | Rendimiento | Caída máxima | Operaciones | Ganadoras |
| --- | --: | --: | --: | --: |
| 39 criptos (antes) | +2.57 % | 2.48 % | 915 | 54 % |
| 32 criptos y 8 nuevos (ahora) | +1.44 % | 2.17 % | 743 | 53 % |

- **Por qué no operaron:** los tokens de Ondo empezaron a cotizar después de VA, y los demás nunca pasaron el umbral.
- **De dónde sale la diferencia:** de las 7 criptos que salieron, que en VA ganaron 547 USDT. El efectivo baja la caída, pero también el rendimiento.
- **Qué no prueba:** no es una validación, porque hay muy pocos datos de estos activos en VA. La regla de elección se fijó antes de ver este resultado.

Para cambiar activos:

```bash
.venv\Scripts\python scripts\agregar_activos.py --agregar "GOLD(XAUT)USDT" EURUSDT --quitar ZIGUSDT --motivo "por qué"
```

El script descarga y audita las velas diarias de cada activo nuevo (al menos 120 seguidas, las que usa el bot), las guarda en `data/cartera/` y anota el cambio con su fecha y motivo en `config/universo.json`. Después hay que correr `scripts\comisiones_mexc.py`, reiniciar el bot y pulsar «Activar bot» en el panel: los activos nuevos arrancan detenidos.

</details>

## Indicadores

Ocho indicadores resumen lo que pasó hasta el cierre de la vela. Se calculan en `bot/features.py`, **la misma definición al entrenar y en vivo**, y cada uno usa solo historia hasta ese cierre. El ejemplo es Bitcoin en dos días reales: el 26 de noviembre (sin señal) y el 2 de diciembre (con señal, vetada).

| Indicador | Cómo se calcula | Qué dice | 26 nov | 2 dic |
| --- | --- | --- | --: | --: |
| **Distancia a la SMA 20** | cierre ÷ media de 20 cierres − 1 | Negativo: está abajo de su media, va en baja | −8.28 % | −4.39 % |
| **Distancia a la EMA 20** | cierre ÷ media exponencial de 20 − 1 | Igual, con más peso en los días recientes | −7.48 % | −6.14 % |
| **Volatilidad de 20 días** | desviación de 20 rendimientos diarios | Cuánto se mueve en un día normal | 2.35 % | 2.27 % |
| **RSI 14** | de 0 a 100, con suavizado de Wilder que arranca con la media de 14 cambios | Abajo de 30 suele llamarse sobrevendido | 27.67 | 26.84 |
| **MACD, histograma** | (EMA 12 − EMA 26) menos su EMA 9, entre el cierre | Positivo: el impulso mejora | −0.141 % | +0.674 % |
| **Posición en Bollinger** | (cierre − SMA 20) ÷ (2 desviaciones de 20 cierres, ddof = 0) | −1 es la banda de abajo; +1, la de arriba | −0.4689 | −0.5317 |
| **ATR 14** | rango medio de 14 días con suavizado de Wilder, entre el cierre | Con él se calculan el stop y el tamaño | 4.81 % | 4.59 % |
| **Volumen relativo** | logaritmo del volumen entre su media de 20 días | Negativo: menos volumen que lo normal | −0.4686 | −0.4202 |

| Quién los usa | Bitcoin (Ridge) | Los otros 39 (LSTM) | LLM | Motor de riesgo y reflejo |
| --- | :-: | :-: | :-: | :-: |
| Rendimientos diarios | Sí | Sí | No | Los usa la máquina del tiempo |
| Distancia a la SMA 20 | No | Sí | Sí | Sí: filtro de compra |
| Volatilidad de 20 días | No | Sí | Sí | No |
| ATR 14 | No | No | Sí | Sí: stop, tamaño y no perseguir |
| EMA 20, RSI, MACD, Bollinger y volumen relativo | No | No | Sí | No |

El MACD y el RSI **no son regla de compra**: los consulta el LLM, se grafican en el panel y los usan los modelos de investigación. Los indicadores del panel se prueban contra esta misma definición en `frontend/src/logica.test.ts`.

**Métricas de riesgo** (`bot/metricas_riesgo.py`): volatilidad anual, Sharpe y Sortino se anualizan con 365 días, porque MEXC cotiza todos los días, y usan una tasa libre de riesgo y una meta de 0 %. VaR y CVaR son históricos, a un día y al 95 %. El CVaR promedia la cola con peso fraccionario en la última observación. Aparecen en la tabla de corridas de la pestaña Resumen y en cada simulación del laboratorio.

## Cómo decide

Tiene dos velocidades: un **cerebro lento**, una vez al día por activo, y un **reflejo rápido**, cada segundo.

| Paso | Qué pasa | Quién lo hace | Cada cuánto |
| --: | --- | --- | --- |
| 1 | Lee velas cerradas y valida activo, orden, huecos, precios y antigüedad | `bot/data.py` | Al cerrar la vela (00:00 UTC, 18:00 en Ciudad de México) |
| 2 | Calcula las variables y pronostica el rendimiento de mañana | Ridge o LSTM, en NumPy | Una vez al día |
| 3 | Propone comprar, mantener o vender, con su justificación | LLM local | Una vez al día, uno a la vez |
| 4 | Aprueba o veta, con 10,000 futuros simulados si es compra | Motor de riesgo y máquina del tiempo | Una vez al día |
| 5 | Si aprueba, arma la compra por 24 horas y guarda todo en una transacción | `bot/agent.py` | Una vez al día |
| 6 | Revisa las condiciones en vivo, compra, y vigila stop, objetivo y stop móvil | Reflejo | **Cada segundo** |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"actorBkg": "#0f1b2b", "actorBorder": "#5fc9dc", "actorTextColor": "#e8eef5", "actorLineColor": "#7d90a6", "signalColor": "#6e8299", "signalTextColor": "#6e8299", "labelBoxBkgColor": "#1d1a10", "labelBoxBorderColor": "#e5be72", "labelTextColor": "#f6e7c4", "loopTextColor": "#6e8299", "sequenceNumberColor": "#0a101a"}}}%%
sequenceDiagram
    autonumber
    participant M as MEXC
    participant A as Agente del activo
    participant N as Modelo en NumPy
    participant L as LLM local
    participant R as Motor de riesgo
    participant X as Reflejo
    M->>A: 120 velas diarias cerradas
    A->>A: valida orden, huecos, precios y antigüedad
    A->>N: 20 días de entradas escaladas
    N-->>A: rendimiento esperado y señal
    A->>L: datos, señal y herramientas de solo lectura
    L-->>A: propuesta en JSON con su porqué
    A->>R: propuesta, cuenta y máquina del tiempo
    alt veto
        R-->>A: mantener, con el motivo escrito
    else aprobada
        R-->>A: monto, stop y objetivo
        A->>X: compra armada por 24 horas
        loop cada segundo
            M->>X: mejor compra y mejor venta de los 40
            X->>X: revisa 5 condiciones
        end
        X->>A: compra ejecutada en Paper
        loop cada segundo
            X->>X: stop, objetivo y stop móvil
        end
    end
```

**Todo lo que tiene que cumplirse para comprar:**

| # | Condición | Bitcoin | Los otros 39 | La revisa |
| --: | --- | --- | --- | --- |
| 1 | Pronóstico mayor que su umbral | +0.05 % | +0.4 % | Modelo, una vez al día |
| 2 | El LLM propone comprar, con un JSON válido | Sí | Sí | LLM, una vez al día |
| 3 | Ningún límite de riesgo roto: dato fresco, sin posición abierta, caída y pérdida diaria en rango | Sí | Sí | Motor de riesgo |
| 4 | La máquina del tiempo deja un resultado medio mayor que 0 R | Sí | Sí | 10,000 repasos |
| 5 | Precio de venta arriba de su SMA 20 | Sí | Sí | Reflejo, cada segundo |
| 6 | Spread de hasta 25 pb y un libro que cubre el monto moviendo el precio 25 pb o menos | Sí | Sí | Reflejo, cada segundo |
| 7 | Sin perseguir: a no más de 1.5 ATR arriba del cierre | Sí | Sí | Reflejo, cada segundo |
| 8 | Riesgo otra vez, con el precio de ese segundo | Sí | Sí | Reflejo, cada segundo |

**Y para vender, basta una:** el precio de compra toca el stop, llega al objetivo, toca el stop móvil, el LLM propone vender al cierre y el riesgo lo acepta, o alguien cierra a mano desde el panel.

<details>
<summary><b>Opciones de la regla</b>, encendidas y apagadas, con su evidencia</summary>

| Opción | Estado | Qué hace | Evidencia en VA (simulado) |
| --- | --- | --- | --- |
| Máquina del tiempo (`maquina_tiempo`) | Encendida | Antes de autorizar una compra repite 10,000 veces los próximos 60 días con las últimas 60 velas y las mismas salidas; si en promedio pierde, no la autoriza. Idea de day-trader-skill | De +2.57 % a +2.95 %, y la caída máxima de 4.68 % a 2.45 % |
| Filtro técnico mínimo (`filtro_minimo` = `sma20`) | Encendido desde el 2026-11-13 | Si la regla elegida en VA no trae filtro, como pasa con los dos modelos de hoy, la compra exige además que el precio esté sobre su SMA 20. Con `""` vuelve la regla tal como salió de VA | De +1.44 % con caída de 2.17 % y 743 operaciones a +1.52 % con 1.61 % y 490 |
| Meta por operación (`objetivo_pct` = 0.13) | Encendida desde el 2026-11-13 | La venta se pone a la entrada × (1 + 13 % + comisión del par). Con 0 vuelve a 4 ATR | Meta: +2.64 % en 932 operaciones. Con 4 ATR: +2.87 % en 820 |
| Orden que espera en el libro (`espera_max_min` = 30) | Encendida | Compra como orden que espera, sin comisión, hasta 30 minutos. Con 0 compra al instante | Se mide en Paper: el replay diario no la reproduce |
| Tope de compras por día (`max_compras_dia` = 0) | Apagada | La cartera no autoriza más compras nuevas por vela que ese número | Sin tope |
| Punto de equilibrio (`proteger_atr` = 0) | Apagado | Al ganar esa cantidad de ATR, el stop sube a la entrada más costos | A 1 ATR dio +2.78 % contra +2.95 % sin él |
| Pausa tras pérdida (`pausa_tras_perdida_dias` = 0) | Apagada | Tras un stop con pérdida, días sin comprar ese activo | Sin pausa |

Cada renglón salió de un replay distinto, con la cartera y los ajustes de ese momento: se comparan entre sí dentro del renglón, no de un renglón a otro. **Regla de la casa:** la regla de decisión se escribe antes del replay; si el resultado es mixto, el cambio queda apagado como opción.

</details>

Si falla MEXC u Ollama, no abre posiciones, lo registra y reintenta solo; los stops siguen protegiendo. Una clave incorrecta o un límite de caída alcanzado requieren intervención humana. Si MEXC deja de listar un par, su agente queda en pausa con ese motivo y no reintenta: sacarlo de `config/universo.json` es decisión humana.

**Desactivar bot**, en la cabecera de cualquier vista, bloquea toda orden nueva y conserva las posiciones; antes de hacerlo avisa cuántas quedan abiertas. **Cerrar todas** es una acción aparte, en «Acciones avanzadas». Al reiniciar se recupera el estado sin duplicar operaciones; las velas perdidas solo revisan stops con su máximo y mínimo.

### El LLM local

Es el analista: explica y propone, **no manda**. Corre en la laptop con Ollama (`qwen3:4b-instruct`), detrás de un gateway propio que pide la cabecera `X-LLM-Key` y solo admite cinco modelos locales. Con 40 activos, uno a la vez, el ciclo diario toma unos 7 minutos (mediana de 22 ciclos, observado).

| Qué | Cómo |
| --- | --- |
| **Recibe** | Solo datos estructurados: símbolo, fecha de la vela, pronóstico, umbral, filtro, señal del modelo, precio, si hay posición y versión del modelo |
| **Puede consultar** | Cuatro herramientas de solo lectura: cuenta, indicadores, límites e historial de 5 decisiones |
| **Contesta** | Un JSON con cuatro campos: acción, símbolo, fecha de la vela y justificación de hasta 600 caracteres |
| **No puede** | Enviar órdenes, cambiar límites ni abrir una posición sin señal del modelo |
| **Si se equivoca** | JSON inválido, otro símbolo u otra fecha: tres intentos, y si no, no opera |
| **Si no responde** | Tres intentos de red, de hasta 180 s cada uno; después pausa ese activo y reintenta a los 5 minutos |
| **En vivo, al 2 de diciembre** | 1,043 respuestas, siempre con 2 herramientas: 948 «mantener», 95 «comprar» y ninguna «vender» |
| **Tiempo de respuesta** | Mediana de 9.1 s, percentil 95 de 13.9 s, mínimo de 5.7 s y media de 12.4 s |

```json
{"accion": "mantener", "simbolo": "BTCUSDT", "fecha_vela": "2026-11-26", "justificacion": "El modelo no da señal de compra…"}
```

**Dos respuestas reales**, con Bitcoin:

> **26 de noviembre, propuso mantener (28.0 s).** «El modelo no da señal de compra (senal_modelo: false), por lo que no se puede proponer una compra. El precio actual es 60558.89 y el pronóstico es 0.000197 (0.0197%), por debajo del umbral de 0.0005 (0.05%). […]»
>
> **2 de diciembre, propuso comprar (129.6 s).** «El modelo da señal de compra (senal_modelo: true) y el pronostico de rendimiento (0.000737) supera el umbral de 0.0005, indicando una expectativa positiva del 0.0737% para el día siguiente. Además, el RSI de 26.84 sugiere que el mercado está en zona de oversold […]»
>
> **Y el motor lo vetó:** «Máquina del tiempo: repitiendo los próximos días con sus últimas velas, esta compra llega primero al objetivo 1 % de las veces y al stop 99 %; en promedio deja −0.81 R.»

### El motor de riesgo

Es código fijo (`bot/risk.py`), sin IA. Revisa en este orden y **se detiene en el primer motivo**, que queda escrito en la base:

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 460, "nodeSpacing": 24, "rankSpacing": 24}}}%%
flowchart LR
    P["Propuesta<br/>del LLM"]:::modelo --> REV
    subgraph REV["Se detiene en la primera que falle"]
        direction TB
        A["1. Acción y activo permitidos"]:::riesgo --> B["2. Bot activo y dato de 26 h o menos"]:::riesgo
        B --> C["3. Sin posición abierta"]:::riesgo
        C --> D["4. Caída menor que 25 % y pérdida del día menor que 5 %"]:::riesgo
        D --> E["5. Señal del modelo y ATR válido"]:::riesgo
        E --> F["6. Máquina del tiempo arriba de 0 R"]:::riesgo
        F --> G["7. Stop abajo del precio y objetivo arriba"]:::riesgo
    end
    REV -- "las 7 se cumplen" --> H["Compra armada<br/>con monto, stop y objetivo"]:::opera
    REV -- "una falla" --> V["Veto: mantener<br/>con su motivo escrito"]:::dato
    style REV fill:none,stroke:#7d90a6,stroke-dasharray:4 4
    classDef dato fill:#0f1b2b,stroke:#7d90a6,color:#e8eef5
    classDef modelo fill:#0f1b2b,stroke:#5fc9dc,color:#e8eef5
    classDef riesgo fill:#1d1a10,stroke:#e5be72,color:#f6e7c4
    classDef opera fill:#10231f,stroke:#5fc9dc,color:#e8eef5
```

| Límite | Valor | Qué evita |
| --- | --: | --- |
| Riesgo por operación | 2 % del cupo | Que una mala compra pese: 25 USDT de 50,000 |
| Exposición máxima por cupo | 80 % | Apalancarse o gastar todo en una compra |
| Pérdida diaria, por activo y de la cartera | 5 % | Seguir comprando en un mal día |
| Caída máxima, por activo y de la cartera | 25 % | Seguir operando una estrategia rota: bloquea y pide una persona |
| Antigüedad del dato | 26 h | Decidir con velas viejas |
| Antigüedad del precio en vivo | 5 s | Comprar o vender con un precio congelado |
| Spread e impacto en el libro | 25 pb | Pagar de más en un mercado sin liquidez |
| Distancia al cierre para entrar | 1.5 ATR | Perseguir el precio |
| Stop inicial y stop móvil | 2 ATR | Dejar correr la pérdida o devolver la ganancia |
| Objetivo | +13 % más la comisión del par | No saber cuándo salir ganando |
| Posiciones por activo | 1 | Recomprar lo que ya se tiene |
| Ventas en corto | Ninguna | MEXC Spot no las permite |

Con valores no finitos (NaN o infinito), el motor rechaza la compra antes de hacer cuentas: falla cerrado. Los límites se cambian en la pestaña Sistema, solo con el bot detenido; el LLM nunca puede hacerlo.

### La máquina del tiempo

Antes de autorizar una compra, el bot **la vive 10,000 veces**. Cada futuro avanza hasta 60 días; cada día copia, al azar, una de las últimas 60 velas del propio activo, escalada al cierre anterior, y aplica las mismas salidas que usaría de verdad.

<p align="center">
  <img src="assets/readme/maquina_tiempo.svg" width="100%" alt="Máquina del tiempo de Bitcoin con la vela del 2 de diciembre de 2026: 10,000 futuros de 60 días. El 98.74 % toca primero el stop, el 1.24 % llega al objetivo y el promedio es −0.81 R.">
</p>

| Resultado del repaso de Bitcoin, vela del 2 de diciembre | |
| --- | --: |
| Futuros que tocaron primero el stop | 98.74 % |
| Futuros que llegaron primero al objetivo de +13.05 % | 1.24 % |
| Futuros que seguían abiertos a los 60 días | 0.02 % |
| Resultado medio, ya con costos | **−0.81 R** |
| Decisión | **Veto** |

**1 R** es lo que se pierde si se toca el stop: 25 USDT con un cupo completo. −0.81 R quiere decir que, en promedio, esa compra perdería unos 20 USDT.

- **Mismas salidas que el bot:** stop a 2 ATR, objetivo de +13 % más la comisión y stop móvil que solo sube.
- **Peor caso primero:** si en una vela caben el stop y el objetivo, cuenta el stop; si el precio salta por debajo del stop, sale a la apertura.
- **Con costos:** descuenta comisión y 5 pb de deslizamiento al entrar y al salir.
- **Repetible:** usa la semilla 19, así que el mismo día da siempre el mismo resultado.
- **Sin historia no hay compra:** con menos de 61 velas, no autoriza.
- **Lo que no es:** no predice. Repite lo reciente; si el mercado viene cayendo, sus futuros también caen. Por eso frena compras en tendencias bajistas, y por eso puede perderse un rebote.

### Cuánto compra y cuándo vende

El tamaño sale del riesgo, no de la confianza: **compra lo que perdería 2 % de su cupo si toca el stop.**

```math
\text{unidades} = \frac{0.02 \times \text{patrimonio del cupo}}{2 \times \text{ATR}}
\qquad
\text{monto} = \min\left(\text{unidades} \times \text{precio},\ \ 0.8 \times \text{patrimonio},\ \ \text{efectivo}\right)
```

**Ejemplo con Bitcoin, al cierre del 26 de noviembre** (60,558.89 USDT, ATR de 2,910.82 y un cupo completo de 1,250):

| Paso | Cuenta | Resultado |
| --- | --- | --: |
| Riesgo | 2 % × 1,250 | 25 USDT |
| Distancia al stop | 2 × 2,910.82 | 5,821.64 USDT |
| Cantidad | 25 ÷ 5,821.64 | 0.0043 BTC |
| Monto | 0.0043 × 60,558.89 | ≈ 260 USDT |
| Stop | 60,558.89 − 5,821.64 | 54,737 USDT |
| Objetivo | 60,558.89 × (1 + 0.13 + 0.0005) | 68,462 USDT |
| Ganancia entre riesgo | 7,903 ÷ 5,822 | 1.36 |
| Acierto para no perder, sin costos ni stop móvil | 1 ÷ (1 + 1.36) | 42.4 % |

Ese día no compró: sin señal. Además, el cupo real de Bitcoin ya era de 1,225.57 USDT, por el stop del 13 de noviembre (UTC).

| Salida | Cuándo | Cómo se ejecuta | Veces, al 2 de diciembre |
| --- | --- | --- | --: |
| **Stop** | El precio de compra baja a la entrada menos 2 ATR | Al instante, recorriendo el libro, con comisión y 5 pb | 13, junto con el móvil |
| **Stop móvil** | El stop sube con el precio, a 2 ATR de distancia, y nunca baja | Igual que el stop | Incluido arriba |
| **Objetivo** | El precio llega a +13 % más la comisión | Orden que espera en el libro: 0 % de comisión | 1 |
| **Cierre diario** | El LLM propone vender y el riesgo acepta | Al instante, recorriendo el libro | 0 |
| **Cierre manual** | Alguien pulsa cerrar en el panel | Al instante, recorriendo el libro | 0 |

**¿Y Kelly?** El criterio de Kelly dice qué fracción apostar según el acierto y la razón entre ganancia y pérdida. Con las 14 operaciones, $`p = 1/14`$ y $`R = 12.45 / 20.05 = 0.62`$:

```math
f^* = p - \frac{1 - p}{R} = 0.071 - \frac{0.929}{0.62} = -1.42
```

Negativo: con esa muestra, Kelly diría no apostar nada. Pero 14 operaciones son muy pocas para estimar $`p`$ y $`R`$, y Kelly castiga mucho ese error. Por eso el bot usa un riesgo fijo de 2 % por cupo, que no depende de adivinar esas dos cifras.

### El reflejo, cada segundo

El reflejo no piensa: **vigila**. Una sola consulta trae la mejor compra y la mejor venta de los 40 pares, y revisar toda la cartera toma 2.4 ms.

```mermaid
flowchart LR
    S(["Sin señal"]):::dato -- "el riesgo<br/>aprueba" --> A(["Compra<br/>armada"]):::riesgo
    A -- "se cumplen<br/>las 5" --> E(["Espera<br/>en el libro"]):::modelo
    E -- "deja de<br/>cumplirse una" --> A
    E -- "la venta baja al límite:<br/>sin comisión" --> P(["En<br/>posición"]):::opera
    E -- "pasan 30 min:<br/>compra al instante" --> P
    A -- "termina<br/>el día" --> X(["Expirada:<br/>escribe qué faltó"]):::dato
    P -- "stop, objetivo<br/>o stop móvil" --> F(["Vendida"]):::opera
    classDef dato fill:#0f1b2b,stroke:#7d90a6,color:#e8eef5
    classDef modelo fill:#0f1b2b,stroke:#5fc9dc,color:#e8eef5
    classDef riesgo fill:#1d1a10,stroke:#e5be72,color:#f6e7c4
    classDef opera fill:#10231f,stroke:#5fc9dc,color:#e8eef5
```

| Situación | Qué hace cada segundo |
| --- | --- |
| **Con posición** | Revisa stop, objetivo y stop móvil. El stop vende al instante; el objetivo es una venta que espera en el libro a su precio, sin comisión |
| **Con compra armada** | Revisa 5 condiciones: señal del día, SMA 20 en vivo, spread y libro, no perseguir y riesgo. Con las 5 deja una orden al mejor precio de compra |
| **La orden espera** | Se llena solo si el precio de venta baja hasta ella, y entonces paga 0 %. Si deja de cumplirse una condición, se cancela. A los 30 minutos, si todo sigue en orden, compra al precio medio del libro visible, con la comisión real del par. Detalle en [`docs/ORDEN_EN_ESPERA.md`](docs/ORDEN_EN_ESPERA.md) |
| **Sin precio fresco** | Con un precio de más de 5 segundos, no opera |
| **Autorizada que no se ejecutó** | Al terminar el día queda como orden expirada, con las condiciones que faltaron. Es la evidencia para ajustar las reglas |

| Medición (observado) | Valor |
| --- | --: |
| Revisión de los 40 activos, sin la red | 2.4 ms |
| Barrido completo con la consulta a MEXC, 909 barridos del 5 de noviembre | p50 31.6 ms, p95 56.5 ms y p99 111.1 ms |
| Intervalo entre barridos | 1.003 s de mediana; ninguno tardó más de 1 s |
| Libros completos que lee por barrido, como máximo | 3 |
| Reintento de un libro que no alcanzó | 5 s |
| Niveles del libro que recorre para salir | 50, con hasta 4 consultas a la vez |
| Pares con menos de 485 USDT en su mejor precio de venta, 5 de noviembre | 24 de 40 |
| Costo de recorrer 300 USDT de libro ese día | 52 pb en PENDLE y ZANO |
| Descarga de internet | ≈ 50 KB por segundo, 4.3 GB al día |

Por eso recorre el libro en vez de suponer el mejor precio: en 24 de 40 pares ese precio no alcanzaba ni para 485 USDT. Las salidas corren en hilos aparte (`bot/salidas.py`), para que un libro lento no retrase la vigilancia de los demás. Con datos móviles conviene espaciar el barrido con `BOT_REFLEJO_S` en `.env`.

<details>
<summary><b>Supuestos del simulador Paper</b> (<code>config/riesgo.json</code>)</summary>

| Supuesto | Valor |
| --- | --- |
| Capital | 50,000 USDT, en 40 cupos iguales |
| Comisión | La real de MEXC por par para la cuenta conectada (`config/comisiones.json`); 0.08 % si falta el dato |
| Orden que espera en el libro | 0 % |
| Precio al instante | Precio medio de recorrer el libro visible, más 5 puntos base de deslizamiento |
| Libro que no alcanza | El resto se valúa al peor precio visible |
| Stop y objetivo en la misma vela | Cuenta el stop |
| Precisión y mínimo | Los del par en MEXC |
| Un fallo de escritura | La decisión y su orden se guardan en una sola transacción: o quedan las dos o ninguna |

</details>

## Dos carteras: Paper y Real

Son dos modos con el mismo cerebro: **Paper decide y ejecuta; Real repite**. El selector PAPER / REAL está en la cabecera del panel.

| | Paper | Real |
| --- | --- | --- |
| Dinero | 50,000 USDT virtuales | El saldo en USDT de tu cuenta Spot de MEXC |
| Precios | Reales, de MEXC, cada segundo | Reales: los llena MEXC |
| Cómo empieza | Detenida en una instalación nueva; después recuerda su estado | **Apagada** |
| Cómo se enciende | «Activar bot» | Clave en `.env`, modo Real y escribir `ACTIVAR REAL` |
| Qué ejecuta | Lo que el motor de riesgo aprueba | Solo lo que Paper ejecute desde que se encendió |
| Tamaño por compra | 2 % de riesgo por cupo | Hasta 10 USDT |
| Tope total invertido | 80 % por cupo | 50 USDT |
| Pérdida del día | 5 % | 5 USDT |
| Tipo de orden | Espera en el libro y, a los 30 min, al instante | MARKET |
| Stop y objetivo | Los vigila el reflejo | Los de Paper: cuando Paper vende, la Real vende lo que compró |
| Órdenes enviadas al 2 de diciembre | 28 ejecutadas | **0** |

```mermaid
flowchart LR
    P["Paper ejecuta<br/>una orden"]:::opera --> Q{"¿Modo?"}:::riesgo
    Q -- apagada --> N["No hace nada"]:::dato
    Q -- sombra --> S["MEXC valida la orden<br/>sin ejecutarla"]:::modelo
    Q -- real --> T{"Topes y saldo<br/>50, 10 y 5 USDT"}:::riesgo
    T -- no alcanza --> O["Omitida<br/>con su motivo"]:::dato
    T -- alcanza --> E["Orden MARKET<br/>con id astro + número"]:::opera
    E --> C["Se consulta por su id<br/>hasta tener respuesta"]:::modelo
    classDef dato fill:#0f1b2b,stroke:#7d90a6,color:#e8eef5
    classDef modelo fill:#0f1b2b,stroke:#5fc9dc,color:#e8eef5
    classDef riesgo fill:#1d1a10,stroke:#e5be72,color:#f6e7c4
    classDef opera fill:#10231f,stroke:#5fc9dc,color:#e8eef5
```

### Cartera Real: tu cuenta Spot de MEXC

La cartera Real repite con dinero real las compras y ventas que Paper ejecuta. Cuando Paper vende por stop, objetivo o stop móvil, la Real vende lo que compró. La vista Real usa el mismo tablero que Paper: arriba el saldo de tu cuenta Spot, lo invertido por el bot, el resultado del día, el máximo por orden y el estado de la clave. En medio, un circuito muestra el camino de cada orden (Paper ejecuta → topes → MEXC Spot) y cuántas compras alcanza tu saldo; con la cartera encendida, el enlace se ilumina. Abajo, los activos de la cuenta y las órdenes reales.

1. En MEXC, en API Management, crea una clave con **View Account Details**, **View Order Details** y **Trade** de Spot. Nunca Withdraw ni Transfer. Si puedes, lígala a tu IP.
2. Copia la Access Key y la Secret Key en `.env`, en `MEXC_API_KEY=` y `MEXC_API_SECRET=`. No las pegues en el chat ni en otro archivo.
3. Reinicia el bot y abre **REAL**. **Probar la clave** pide a MEXC validar una orden de prueba que nunca se ejecuta.
4. Pon USDT en tu cuenta **Spot**. El bot solo usa ese saldo y nunca retira.
5. Elige un modo:
    - **Apagada:** no envía nada.
    - **Sombra:** arma cada orden y MEXC la valida con `/api/v3/order/test`, sin ejecutarla.
    - **Real:** envía las órdenes. Pide escribir `ACTIVAR REAL`.

Al encenderla solo repite lo que Paper ejecute desde ese momento. Cada compra va a mercado por hasta `max_orden_usdt`, mientras lo invertido no pase de `tope_total_usdt`; si el resultado del día llega a `−perdida_diaria_usdt`, no compra más ese día. Los topes por omisión son 50, 10 y 5 USDT; se cambian en `config/real.json`:

```json
{"tope_total_usdt": 50, "max_orden_usdt": 10, "perdida_diaria_usdt": 5}
```

Cada orden lleva un id de cliente `astro<id de la orden Paper>`. Si se pierde la respuesta de MEXC, el bot la consulta por ese id antes de hacer nada más, así no la duplica: nada nuevo sale mientras una orden siga sin respuesta. Si MEXC rechaza una orden, las compras quedan en pausa y las ventas siguen. Todo queda en la tabla de órdenes reales del panel, con uno de estos estados: omitida, probada, enviando, ejecutada, sin ejecutar, error o no enviada.

> [!WARNING]
> La Real no deja órdenes stop en MEXC: su stop es el de Paper y lo vigila el bot cada segundo. Con la laptop suspendida o apagada, una posición real queda sin stop. Usa topes que puedas perder completos.

Sin IP ligada, MEXC vence la clave a los 90 días; se renueva desde la misma página. Con la clave conectada, `.venv/Scripts/python scripts/comisiones_mexc.py` guarda en `config/comisiones.json` la comisión real de cada par para tu cuenta; reinicia el bot para que la simulación la cobre. Un par sin dato usa la comisión general de Sistema.

## El panel

Una terminal financiera en React y TypeScript que corre en http://127.0.0.1:8770. El navegador **nunca habla con MEXC ni guarda claves**: todo pasa por la API local. Son nueve pestañas, la vista Real y el Asistente.

| Vista | Qué muestra |
| --- | --- |
| **Radar** | Los 40 activos con precio, spread, pronóstico, posición, stop, objetivo y cuántas condiciones de compra cumple cada uno, con su detalle. Se actualiza cada segundo |
| **Mercado** | Velas desde que el activo cotiza (BTC, 2,808 velas del 2019-03-21 al 2026-11-26), Bollinger, SMA 20 y EMA 20 sobre el precio; RSI, MACD, ATR y volatilidad debajo; cruz con fecha y valores; rangos de 1 mes a todo; vela en curso en 1 día, 1 h y 5 min |
| **Resumen** | Patrimonio frente a la canasta, caída máxima y la comparación de corridas en vivo y replays con sus métricas de riesgo |
| **Operaciones** | Historial de compras y ventas, órdenes simuladas y las condiciones que faltaron en las que expiraron |
| **Cartera Real** | Saldo Spot, lo invertido, resultado del día, circuito de la orden (Paper → topes → MEXC), activos y órdenes reales |
| **Estrategia** | Modelo elegido, experimentos, ventanas, curvas de aprendizaje, sesgo y varianza, umbrales probados, modelos de investigación y observatorio |
| **Cerebro** | Constelación de componentes que se mueve solo con eventos reales del bot, por SSE |
| **Auditoría** | Cada decisión con sus indicadores, propuesta, motivos y resultado, y la bitácora de errores |
| **Sistema** | Ollama, MEXC, energía, latencias p50, p95 y p99, límites de riesgo, contraseña, API documentada y apagado |
| **Universo** | Notas del desarrollo conectadas como constelación y línea de tiempo |
| **Asistente** | Preguntas sobre la cartera al LLM local, en modo de solo lectura |

El **observatorio** (en Estrategia) vigila la calidad sin tocar el bot: predicciones en sombra frente al pronóstico cero, correlaciones de 90 días, captura del radar cada segundo, deterioro del error y ficha de cada decisión. Llevaba 591,966 capturas acumuladas y guarda las últimas 86,400. Detalle en [`docs/OBSERVATORIO.md`](docs/OBSERVATORIO.md).

## Arquitectura

```mermaid
flowchart TB
    subgraph NAV["Navegador"]
        UI["Panel React y TypeScript<br/>9 pestañas, Real y Asistente"]:::modelo
    end
    subgraph LAP["Laptop, solo 127.0.0.1"]
        API["API FastAPI<br/>40 rutas, 35 con sesión"]:::modelo
        CAR["Cartera<br/>40 agentes independientes"]:::opera
        CER["Cerebro diario<br/>datos, modelo, LLM y riesgo"]:::riesgo
        REF["Reflejo<br/>cada segundo"]:::riesgo
        REAL["Cartera Real<br/>apagada por omisión"]:::opera
        OBS["Observatorio<br/>solo observa"]:::dato
        DB[("SQLite<br/>17 tablas")]:::dato
        MOD["models/<br/>Ridge y LSTM en NumPy"]:::modelo
        OLL["Ollama<br/>qwen3 4b, local"]:::modelo
    end
    MEXC["MEXC Spot<br/>velas, libro, cuenta y órdenes"]:::dato
    UI -- "sesión HttpOnly" --> API
    API --> CAR
    CAR --> CER
    CAR --> REF
    CER --> MOD
    CER -- "gateway con clave" --> OLL
    CER --> DB
    REF --> DB
    REF --> OBS
    DB --> REAL
    MEXC -- "velas diarias" --> CER
    MEXC -- "libro, cada segundo" --> REF
    REAL -- "órdenes firmadas, con topes" --> MEXC
    style NAV fill:none,stroke:#7d90a6,stroke-dasharray:4 4
    style LAP fill:none,stroke:#7d90a6,stroke-dasharray:4 4
    classDef dato fill:#0f1b2b,stroke:#7d90a6,color:#e8eef5
    classDef modelo fill:#0f1b2b,stroke:#5fc9dc,color:#e8eef5
    classDef riesgo fill:#1d1a10,stroke:#e5be72,color:#f6e7c4
    classDef opera fill:#10231f,stroke:#5fc9dc,color:#e8eef5
```

**Lo que sostiene el diseño:**

- **Una sola definición.** `bot/features.py` calcula los indicadores igual al entrenar, en el replay y en vivo; los notebooks copian ese mismo código.
- **Un solo lugar con órdenes.** Solo `bot/real.py` conoce la ruta de órdenes de MEXC, y una prueba falla si otro archivo de `bot/` la llama.
- **Todo o nada.** Cada ciclo se guarda en una transacción: queda completo o no queda nada. Al reiniciar se recupera sin duplicar.
- **Fallas aisladas.** Un activo con error queda en pausa y los otros 39 siguen. Los stops protegen aunque falle el cerebro.
- **Sin nube.** Modelos en NumPy, LLM en Ollama y base en SQLite, todo en la laptop.

<details>
<summary><b>Los 27 módulos del bot</b>, qué hace cada uno</summary>

| Módulo | Qué hace |
| --- | --- |
| `agent.py` | Ciclo diario: observa, pronostica, propone, controla, arma y registra |
| `cartera.py` | Organiza los 40 agentes, reparte cupos y revisa los límites de toda la cartera |
| `reflejo.py` | Cada segundo revisa condiciones de compra y de venta y ejecuta en Paper |
| `salidas.py` | Ventas prioritarias por activo, recorriendo el libro |
| `risk.py` | Controles deterministas: aprueba o veta, y calcula monto, stop y objetivo |
| `maquina_tiempo.py` | 10,000 repasos de los próximos 60 días antes de comprar |
| `model.py` | Ridge, MLP y LSTM en NumPy, con revisión de integridad al cargar |
| `features.py` | Indicadores, ventanas y escalador |
| `data.py` | Auditoría, limpieza y partición de velas, sin mirar el futuro |
| `llm.py` | Propuestas del LLM local, con esquema y validación |
| `paper.py` | Simulador: saldo, precisión, mínimo, comisión, deslizamiento y libro |
| `real.py` | Cartera Real: repite en Spot lo que Paper ejecuta, con topes |
| `mexc.py` | Datos públicos de MEXC, de solo lectura |
| `cuenta_mexc.py` | Saldos y comisiones de la cuenta, de solo lectura |
| `api.py` | Backend con sesión: control, datos del panel y gateway del LLM |
| `security.py` | Sesiones, límite de intentos, encabezados y validación de origen |
| `store.py` | SQLite con una transacción por ciclo |
| `config.py` | Lee `.env`; las claves no salen de ahí |
| `events.py` | Eventos reales del bot, que mueven la constelación del panel |
| `observatorio.py` | Observación prospectiva, sin permisos de ejecución |
| `metricas_riesgo.py` | Sharpe, Sortino, VaR y CVaR |
| `report.py` | Resultados por corrida, siempre con el mismo cálculo |
| `historial.py` | Cada compra con su venta y su resultado |
| `notes.py` | Notas del desarrollo con enlaces |
| `energia.py` | Corriente, batería y petición de no suspender |
| `lanzar.py` | Abre Astrolabio desde el escritorio |
| `preparar.py` | Crea `.env` con claves aleatorias; nunca lo sobrescribe |

</details>

<details>
<summary><b>Las 40 rutas de la API</b></summary>

El esquema completo está en `/api/openapi.json` y en la pestaña Sistema; las dos piden sesión. El gateway del LLM pide su propia clave.

| Método | Ruta | Qué hace | Sesión |
| --- | --- | --- | --- |
| GET | `/api/salud` | Comprueba que el servidor responde. Es pública y no devuelve datos. | no |
| GET | `/api/openapi.json` | Esquema OpenAPI completo de la API. | sí |
| POST | `/api/login` | Abre una sesión con la clave del panel. Tras 5 intentos fallidos seguidos desde una IP, la bloquea 30 segundos. | no |
| GET | `/api/acceso` | Indica si hay contraseña personal y desde cuándo. Nunca devuelve la contraseña ni su huella. | sí |
| PUT | `/api/acceso` | Guarda la contraseña personal como huella scrypt. Pide la clave actual, con el mismo límite de intentos que el login, y cierra las demás sesiones. | sí |
| POST | `/api/logout` | Cierra la sesión y revoca su cookie. | no |
| POST | `/api/control/iniciar` | Activa la cartera: el cerebro revisa cada vela diaria y el reflejo vigila cada segundo. | sí |
| POST | `/api/control/pausar` | Pausa la cartera a mano: no decide ni envía órdenes, y conserva las posiciones. | sí |
| POST | `/api/control/detener` | Detiene la cartera: bloquea toda orden nueva y conserva las posiciones, sin liquidarlas. | sí |
| POST | `/api/control/ciclo` | Revisa ahora si hay velas nuevas. No acelera nada: cada vela solo se procesa una vez. | sí |
| POST | `/api/control/cerrar-posicion` | Cierra en Paper la posición de un activo, o todas las abiertas si no se indica símbolo. | sí |
| POST | `/api/apagar` | El servidor corre sin ventana: esta es la forma de apagarlo. Cada ciclo guarda en una transacción, así que no queda nada a medias. | sí |
| GET | `/api/config` | Límites de riesgo vigentes. | sí |
| PUT | `/api/config` | Cambia los límites de riesgo. Solo con el bot detenido; el LLM nunca puede hacerlo. | sí |
| GET | `/api/estado` | Estado del bot y la cuenta de un activo, con su última decisión y su modelo. | sí |
| GET | `/api/radar` | Radar de la cartera: precio, spread, condiciones de compra y resultado de cada activo. | sí |
| GET | `/api/velas` | Velas diarias guardadas de un activo, hasta 1,000. Con historia, desde que cotiza: antepone las de data/cartera que la base no tiene. | sí |
| GET | `/api/velas-intradia` | Últimas 200 velas de 5 min (5m), de 1 h (60m) o diarias (1d, con la del día en curso) de un activo, leídas de MEXC en solo lectura; se repiten durante 30 s. | sí |
| GET | `/api/decisiones` | Decisiones del cerebro: pronóstico, propuesta del LLM y resultado del control de riesgo. | sí |
| GET | `/api/ordenes` | Órdenes Paper ejecutadas y rechazadas. | sí |
| GET | `/api/patrimonio` | Serie de patrimonio de una corrida, en vivo o replay. | sí |
| GET | `/api/errores` | Bitácora de errores: qué falló, por qué y qué hizo el bot. | sí |
| GET | `/api/comparacion` | Compara la corrida en vivo y los replays con y sin LLM frente a comprar y mantener. | sí |
| GET | `/api/sistema` | Estado de Ollama local, de los datos de MEXC, del reflejo y de la energía del equipo. | sí |
| GET | `/api/cerebro` | Componentes del agente, su estado y sus conexiones, para la constelación del panel. | sí |
| GET | `/api/eventos` | Eventos en vivo por SSE para animar el panel. El flujo se corta al cerrar sesión. | sí |
| GET | `/api/laboratorio` | Métricas y archivos de entrenamiento de los modelos en uso. | sí |
| GET | `/api/modelos/versiones` | Identidad del modelo cargado y estado de salidas Paper, sin secretos. | sí |
| GET | `/api/observatorio` | Monitor prospectivo independiente: no ejecuta órdenes ni abre TE. | sí |
| GET | `/api/observatorio/replay` | Reproduce capturas del radar; no simula fills ni modifica cartera. | sí |
| GET | `/api/notas` | Notas del desarrollo y sus enlaces, para el universo. | sí |
| POST | `/api/notas` | Guarda una nota del desarrollo. Rechaza textos que parezcan secretos. | sí |
| POST | `/api/asistente` | Responde preguntas sobre la cartera con el LLM local, en modo de solo lectura. | sí |
| POST | `/llm/chat` | Gateway privado de Ollama local. Exige la cabecera X-LLM-Key y solo admite modelos locales. | no |
| GET | `/{ruta:path}` | Sirve los archivos del panel ya compilado. | no |
| GET | `/api/cuenta-mexc` | Saldo real de la cuenta MEXC en solo lectura. Sin clave en .env, explica cómo conectarla. | sí |
| GET | `/api/historial` | Historial de operaciones en vivo: cada compra con su venta, su resultado y si se compró en alta o en baja respecto al día anterior. | sí |
| GET | `/api/real` | Cartera Real: modo, topes, posiciones y órdenes reales. Arranca apagada. | sí |
| POST | `/api/real/modo` | Apaga, pone en sombra o enciende la cartera Real; encenderla pide escribir la confirmación. | sí |
| POST | `/api/real/verificar` | Prueba si la clave puede operar Spot con una orden que MEXC valida sin ejecutarla. | sí |

</details>

<details>
<summary><b>Las 17 tablas</b></summary>

| Tabla | Qué guarda |
| --- | --- |
| `runs` | Cada corrida, en vivo o replay, con sus parámetros |
| `velas` | Velas diarias cerradas |
| `procesadas` | Qué velas ya decidió cada activo, para no operar dos veces la misma |
| `decisiones` | Pronóstico, indicadores, propuesta, justificación, motivos y resultado |
| `ordenes` | Órdenes Paper ejecutadas, rechazadas y expiradas, con su comisión y supuesto de costo |
| `cuentas` | Efectivo, posición, stop, objetivo y compra armada de cada activo |
| `patrimonio` | Serie de patrimonio por vela |
| `errores` | Qué falló, por qué y qué hizo el bot |
| `estado` | Activo, pausado, detenido o bloqueado, con su motivo |
| `configuracion` | Cambios de límites, con su fecha |
| `acceso` | Huella scrypt de la contraseña |
| `sesiones` | Huella SHA-256 de cada sesión y su vencimiento |
| `salidas_pendientes` | Ventas que el reflejo reintenta en cada barrido |
| `real_estado` | Modo de la cartera Real y resultado de la prueba de la clave |
| `ordenes_reales` | Cada orden real: prueba, envío, ejecución y resultado |
| `capturas` (observatorio) | Radar por segundo, hasta 86,400 capturas |
| `sombra` (observatorio) | Predicciones del modelo y de un candidato sobre los mismos datos |

</details>

## Modelos de investigación (CPU)

`research/modelos_avanzados.py` entrena en CPU, con PyTorch, cuatro familias de modelos sobre BTC diario con las mismas 9 variables: el rendimiento y los ocho indicadores. Toma 259 s.

- **TE nunca se usa:** la tabla se corta en el último objetivo de VA.
- **VA se parte en dos:** del 2024-08-07 al 2025-02-28 (206 ejemplos) se eligen épocas, arquitecturas y el mejor punto de control; del 2025-03-01 al 2025-09-23 (207 días) solo se mide.
- **Dónde ver los resultados:** en `models/avanzados/resultados.json` y en la pestaña Estrategia.
- **No deciden operaciones:** son simulaciones; el bot sigue con el modelo entrenado en T4.

```bash
.venv\Scripts\python research\modelos_avanzados.py
```

**Pronóstico del rendimiento del día siguiente.** Cada modelo se mide en la mitad que solo mide (simulado). La regla compra si el pronóstico supera 0.05 %, con 0.10 % de costo por lado. Comprar y mantener dio +31.5 % en ese periodo.

| Modelo | Parámetros | RMSE | Dirección | Regla | Caída | Sharpe |
| --- | --: | --: | --: | --: | --: | --: |
| Pronóstico cero | 0 | 0.02191 | sin dato | sin operaciones | 0 % | sin dato |
| **Ridge α = 1000, solo rezagos** | 21 | **0.02168** | **54.6 %** | **+59.4 %** | 14.4 % | **2.65** |
| Ridge α = 1000, 9 variables | 181 | 0.02173 | 52.2 % | +44.0 % | 9.5 % | 2.45 |
| LSTM | 5,537 | 0.02196 | 48.8 % | +24.2 % | 12.7 % | 1.69 |
| GRU | 4,161 | 0.02211 | 49.3 % | +18.3 % | 18.7 % | 1.01 |
| LSTM bidireccional (la elegida por validación) | 11,073 | 0.02209 | 51.7 % | +14.2 % | 13.2 % | 0.86 |
| MLP con Swish, AdamW y ReduceLROnPlateau | 31,489 | 0.02184 | 52.7 % | +17.1 % | 9.1 % | 1.13 |

Ninguna red recurrente supera al pronóstico cero en RMSE, y la MLP lo supera apenas. Ridge con solo rezagos es la configuración del modelo en producción. Se eligió con todo VA, esta mitad incluida, así que su cifra aquí no es independiente. Pasa lo mismo que en la T4: con un solo activo, el modelo más chico tuvo el menor error.

<details>
<summary><b>Autoencoders, escenarios generados y Double DQN</b></summary>

**Autoencoders.** Comprimen las 9 variables del día en 3 factores. El autoencoder con ruido (σ = 0.1), elegido por validación, reconstruye mejor que PCA:

| Modelo | Error de reconstrucción en la mitad que mide |
| --- | --: |
| PCA, 3 componentes | 0.0886 |
| Autoencoder | 0.0575 |
| **Autoencoder con ruido** | **0.0566** |

Sus factores no pronostican mejor: Ridge sobre ellos da un RMSE de 0.02190, igual que el pronóstico cero.

**Escenarios generados.** Un VAE y una GAN condicionales generan 16 días de rendimientos según la volatilidad de las 20 sesiones previas.

| Fuente, a 16 días | Desviación | VaR al 95 % | CVaR al 95 % |
| --- | --: | --: | --: |
| Ventanas reales de VA | 6.46 % | 6.74 % | 8.89 % |
| VAE condicional | 2.64 % | 1.33 % | 2.44 % |
| **GAN condicional** | 4.28 % | 7.75 % | **10.10 %** |
| Remuestreo de días de entrenamiento | 14.34 % | 17.73 % | 25.19 % |

La GAN se acerca más a las colas reales. El VAE las subestima y casi no reacciona a la volatilidad. Remuestrear días de entrenamiento las exagera, porque esos años fueron más volátiles.

**Agente Double DQN.** Decide al cierre entre efectivo y comprado; cada cambio paga 0.10 % en la apertura siguiente. No vende en corto, porque MEXC Spot no lo permite. Entrenó 40 episodios y 19,099 actualizaciones en 72.4 s.

| Política | Rendimiento | Caída | Sharpe | Sortino | Días comprado |
| --- | --: | --: | --: | --: | --: |
| Double DQN | +27.9 % | 12.2 % | 1.48 | 2.36 | 77 % |
| Siempre comprado | +31.5 % | 19.0 % | 1.36 | 2.14 | 100 % |
| Q-learning tabular | 0 % | 0 % | sin dato | sin dato | 0 % |

La validación eligió el episodio 3 de 40, todavía con mucha exploración: su política se parece a quedarse comprado, y saliendo algunos días cae menos. El Q-learning tabular aprendió a no comprar nunca.

</details>

<details>
<summary><b>Estrategias intradía de 15 minutos</b>: tres candidatas, ninguna promovida</summary>

Se midieron en BTC, ETH y SOL con 8,553 velas de 15 minutos por activo, del 2026-08-12 al 2026-11-09, en tres ventanas de entrenamiento y una de validación. El resultado es simulado; el periodo del 2026-10-31 en adelante sigue sin consultar.

| Candidata | Operaciones en VA | Acierto | Factor de beneficio | Rendimiento en VA | Con costos altos | Ventanas con ganancia |
| --- | --: | --: | --: | --: | --: | --: |
| Tendencia | 93 | 31 % | 0.51 | −1.20 % | −2.73 % | 1 de 4 |
| Recuperación | 23 | 48 % | 0.80 | −0.11 % | −0.61 % | 0 de 4 |
| Ruptura | 52 | 48 % | 1.23 | +0.21 % | −0.62 % | 1 de 4 |

Ninguna muestra una ventaja estable, y los costos pesan tanto como la regla: con el doble de comisión y 10 pb de deslizamiento, las tres pierden en todas las ventanas. No se promovió ninguna. Estudio completo en [`docs/RESULTADOS_INTRADIA.md`](docs/RESULTADOS_INTRADIA.md).

</details>

## Comparación con y sin LLM

¿El LLM aporta algo frente a seguir solo la regla del modelo? Se midió una vez en TE, con Bitcoin y los últimos 60 días, del 2026-09-05 al 2026-11-03 (simulado, corrida única del 2026-11-13):

| Quién decide | Rendimiento | Caída máxima | Operaciones | Ganadoras |
| --- | --: | --: | --: | --: |
| **Regla del modelo, sin LLM** | **−0.61 %** | **3.71 %** | 13 | 54 % |
| Con el LLM | −3.13 % | 5.22 % | 5 | 20 % |
| Comprar y mantener | −3.13 % | sin dato | sin dato | sin dato |

La regla sola fue mejor: con el LLM hubo menos operaciones y acertó menos. Es un solo activo y un periodo corto, y corrió con la configuración de ese momento, antes de la meta de 13 % y del filtro SMA 20: **la configuración de hoy no tiene validación en TE**, solo simulación en VA y evidencia prospectiva en Paper. El LLM se queda porque explica cada decisión y porque solo puede proponer.

Con el backend abierto, cada corrida queda en la pestaña Resumen, etiquetada como replay:

```bash
.venv\Scripts\python research\replay.py --decisor regla --dias 60
```

```bash
.venv\Scripts\python research\replay.py --decisor llm --dias 60
```

```bash
.venv\Scripts\python research\replay.py --decisor regla --cartera --dias 400
```

Por defecto usa validación. Para TE exige `--conjunto TE --confirmo-abrir-te`, solo con el modelo final. Esa corrida ya se hizo una vez, el 2026-11-13: no la repitas. El replay ejecuta en la apertura siguiente con velas diarias: no reproduce el reflejo por segundo, porque no hay historia de cada segundo. No cuenta como observaciones nuevas de la conexión actual.

## Instalación y uso

Doble clic en **Astrolabio**, el acceso del escritorio. Arranca el servidor en segundo plano y abre el panel en su propia ventana. Cerrar la ventana no apaga el bot, para que siga vigilando: se apaga en la pestaña Sistema, con **Apagar Astrolabio**.

La primera vez, o en otra computadora, usa **Iniciar Bot.cmd**: prepara lo que falte y crea `.env` con claves aleatorias. La primera clave del panel es `BOT_ADMIN_KEY`. Después puedes poner una contraseña tuya en la pestaña Sistema, sección Tu contraseña: se guarda solo su huella scrypt en la base local y la clave de `.env` sigue sirviendo para recuperar el acceso. Las sesiones duran 8 horas y sobreviven a los reinicios del bot: la base guarda solo la huella SHA-256 de cada sesión y su vencimiento, nunca la sesión misma, y cerrar sesión la borra.

**Requisitos:** Python 3.13, Node 20 o posterior y [Ollama](https://ollama.com/download/windows) abierto con el modelo:

```bash
ollama pull qwen3:4b-instruct
```

**Manualmente, paso a paso:**

```bash
py -3.13 -m venv .venv
```

```bash
.venv\Scripts\python -m pip install -r requirements.txt
```

```bash
.venv\Scripts\python -m bot.preparar
```

```bash
cd frontend && npm install && npm run build
```

```bash
.venv\Scripts\python -m bot
```

El servidor registra sus mensajes en `data/servidor.log`. El panel queda en http://127.0.0.1:8770. La documentación de la API está en la pestaña Sistema, sección API documentada, y el esquema OpenAPI completo en `/api/openapi.json`; las dos piden sesión.

<details>
<summary><b>Variables de <code>.env</code></b>, todas sin valor en el repositorio</summary>

| Variable | Para qué | Obligatoria |
| --- | --- | :-: |
| `BOT_ADMIN_KEY` | Clave inicial del panel y de recuperación. La crea `bot.preparar` al azar | Sí |
| `BOT_LLM_KEY` | Clave del gateway del LLM. La crea `bot.preparar` al azar | Sí |
| `BOT_OLLAMA_URL`, `BOT_LLM_MODEL` | Dirección y modelo de Ollama | No |
| `BOT_PORT`, `BOT_DB` | Puerto del panel (8770) y ruta de la base | No |
| `BOT_DECISOR` | `llm` o `regla` | No |
| `BOT_REFLEJO_S` | Segundos entre barridos | No |
| `BOT_SIN_SUSPENDER` | Con `1`, el equipo no se suspende mientras corre el bot | No |
| `MEXC_API_KEY`, `MEXC_API_SECRET` | Cuenta de MEXC: saldo, comisiones y cartera Real. Sin ellas, Paper funciona igual | No |

`.env` está en `.gitignore`. Nunca uses variables `VITE_` para secretos: Vite las mete en el código que llega al navegador.

</details>

<details>
<summary><b>Que arranque solo y no se pierda el cierre diario</b></summary>

Mientras la laptop está suspendida, Astrolabio no corre, y al despertarla no vuelve solo. Para que arranque en segundo plano, sin abrir ventana, cada vez que inicias sesión o desbloqueas la laptop, y para que Windows la despierte a las 23:50 UTC, diez minutos antes del cierre de la vela diaria, si está suspendida y conectada a la corriente:

```bash
powershell -ExecutionPolicy Bypass -File scripts\inicio_automatico.ps1
```

Crea la tarea «Astrolabio» del Programador de tareas, solo para tu usuario; si el bot ya corre, no hace nada. Con batería Windows no despierta el equipo, y apagado del todo nada puede correr: para no perder el ciclo, déjala suspendida y conectada, no apagada. Para quitar la tarea, el mismo comando con `-Quitar`.

Windows suspende esta laptop tras 1 hora sin uso, y suspendida no corre el ciclo diario. Para evitarlo mientras el bot corre, agrega `BOT_SIN_SUSPENDER=1` a `.env` y vuelve a abrir Astrolabio. La pantalla sí se apaga, gasta más batería y con la tapa cerrada Windows puede suspender igual. No cambia ningún ajuste de energía: al apagar Astrolabio, Windows lo olvida.

Para recrear el acceso del escritorio:

```bash
powershell -ExecutionPolicy Bypass -File scripts\crear_acceso.ps1
```

</details>

## Seguridad

Las claves viven solo en `.env`, que git ignora; `.env.example` trae los nombres sin valores. Qué se protege, qué hacer si una clave se filtra y cómo avisar de un problema: **[SECURITY.md](SECURITY.md)**.

| Protección | Cómo |
| --- | --- |
| **Claves fuera del repositorio** | Solo en `.env`. `scripts/revisar_secretos.py` revisa todo el historial antes de cada `git push` y cancela la subida si encuentra algo, sin mostrar ningún valor. GitHub añade secret scanning y push protection |
| **Clave de MEXC sin retiros** | Permisos de ver cuenta, ver órdenes y operar Spot. Nunca Withdraw ni Transfer |
| **Dinero real detrás de un interruptor** | La Real arranca apagada, pide escribir `ACTIVAR REAL` y opera con topes de 50, 10 y 5 USDT. El panel no tiene ruta para mandar una orden a mano ni para retirar |
| **Un solo módulo con órdenes** | `bot/real.py` solo conoce `/api/v3/order` y `/api/v3/order/test`; una prueba falla si otro archivo de `bot/` las llama |
| **Panel local** | Escucha en `127.0.0.1` y rechaza otros nombres de host |
| **Sesiones** | Token aleatorio de 8 horas en una cookie `HttpOnly` y `SameSite=Strict`; la base guarda solo su huella SHA-256 |
| **Contraseña** | Huella scrypt con sal; nunca la contraseña |
| **Fuerza bruta** | 5 intentos fallidos seguidos bloquean esa IP 30 segundos. No cree en `X-Forwarded-For` |
| **Rutas** | 35 de 40 piden sesión; las otras son salud, entrar, salir, los archivos del panel y el gateway del LLM, que pide su propia clave |
| **Navegador** | CSP sin `'unsafe-inline'`, `X-Frame-Options: DENY`, `nosniff`, `no-referrer` y una `Permissions-Policy` cerrada |
| **LLM acotado** | Solo Ollama local, con salida validada por esquema; no envía órdenes ni cambia límites |
| **Errores** | El panel muestra un texto fijo; la traza se queda en el log local |

```bash
.venv\Scripts\python scripts\revisar_secretos.py
```

## Pruebas

**715 pruebas automáticas:** 652 de Python en 38 archivos y 63 del panel, más 17 verificaciones del observatorio y de las salidas. En GitHub, [`ci.yml`](.github/workflows/ci.yml) corre en cada push: tipos, pruebas y build del panel, y compila todo el código de Python.

| Qué se prueba | Pruebas |
| --- | --: |
| Motor de riesgo | 79 |
| API y sesiones | 66 |
| Reflejo por segundo | 54 |
| Agente y ciclo diario | 46 |
| Modelos en NumPy iguales a Keras | 36 |
| Cartera de 40 activos | 29 |
| Laboratorio de entrenamiento | 26 |
| Cliente de MEXC | 24 |
| LLM, seguridad y notas | 69 |
| Simulador Paper | 21 |
| Indicadores y que no miren el futuro | 38 |
| Cuenta de MEXC, cartera Real y comisiones | 29 |
| Datos, base, reportes, notebooks y lo demás | 135 |
| **Python** | **652** |
| **Panel** (Vitest) | **63** |

Nueve escenarios de error tienen pruebas automáticas:

| Error | Prueba |
| --- | --- |
| API sin respuesta o con límite | `test_api_sin_respuesta_o_con_limite_pausa_registra_y_no_opera` |
| Dato atrasado | `test_dato_atrasado_pausa_y_no_opera` |
| Ollama detenido | `test_ollama_detenido_pausa_nuevas_decisiones_sin_operar_ni_consumir_la_vela` |
| JSON inválido | `test_json_invalido_no_opera` |
| Clave incorrecta | `test_clave_incorrecta_del_gateway_pausa_sin_reintento_automatico`, `test_gateway_rechaza_clave_ausente_o_incorrecta` |
| Saldo insuficiente | `test_saldo_insuficiente_rechaza_y_registra_sin_cambiar_la_cuenta` |
| Evento duplicado | `test_evento_duplicado_no_opera_dos_veces_la_misma_vela` |
| Reinicio del backend | `test_reinicio_del_backend_recupera_estado_sin_duplicar` |
| Botón de detención | `test_boton_detener_bloquea_ordenes_sin_liquidar_la_posicion` |

<details>
<summary><b>Cómo correrlas, y otras comprobaciones</b></summary>

```bash
.venv\Scripts\python -m pip install -r requirements-research.txt
```

```bash
.venv\Scripts\python -m pip install torch==2.12.1+cpu --index-url https://download.pytorch.org/whl/cpu
```

```bash
.venv\Scripts\python -m pytest -q
```

```bash
.venv\Scripts\python -m pytest -q verificaciones
```

```bash
cd frontend && npx vitest run
```

Hay días sin señal, y entonces no se ve ninguna compra en vivo. Para ver la cadena completa con precios reales, sin tocar el bot ni su base de datos, esta prueba fuerza el umbral en memoria durante 60 segundos. No es una señal real. El 5 de noviembre compró 39 de 40 activos en el primer minuto, sin rechazos; ZANO esperó por un spread de 38.8 pb:

```bash
.venv\Scripts\python research\prueba_cadena.py 60
```

Para exportar los registros a CSV, aun con el bot encendido:

```bash
.venv\Scripts\python scripts\exportar_registros.py
```

</details>

**Lo que encontraron midiendo.** El 6 de noviembre el barrido pasó a 2,248 ms de mediana con 11 posiciones, porque vigilar cada posición leía su libro aunque no fuera a vender. Se corrigió, quedó en 31.9 ms y hay una prueba para que no regrese. Al 2 de diciembre la bitácora tenía 62 errores: 46 cortes de red con MEXC, 11 de Ollama detenido y 5 de pares que MEXC dejó de listar. En los dos primeros casos reintentó solo; en el último quedó en pausa. Ninguno abrió una operación.

## Cómo cumple la rúbrica

Dónde ver cada criterio de la rúbrica del proyecto (2026-11-26). Lo marcado como simulado o validado viene de replays; lo observado, del bot en marcha.

| Criterio | Evidencia en el proyecto |
| --- | --- |
| 1. App: FrontEnd y BackEnd | Panel React y TypeScript (`frontend/`), API FastAPI en 127.0.0.1 (`bot/api.py`) y MEXC solo detrás del servidor (`bot/mexc.py`, `bot/real.py`): el navegador nunca habla con el broker. Diagrama en [Arquitectura](#arquitectura). Mercado con velas e indicadores, estados de carga y error, y vista para celular. API documentada en Sistema y en `/api/openapi.json`. Claves solo en `.env`, nunca en el navegador ni en Git. Además de Paper, **opera con dinero real**: la cartera Real arranca apagada, se enciende solo escribiendo `ACTIVAR REAL` y opera dentro de topes en USDT. Decisiones y órdenes en SQLite, exportables a CSV. CI en `.github/workflows/ci.yml`. El tiempo real es un sondeo de 1 s, sin WebSocket. |
| 2. Consideraciones financieras | Decide solo con velas cerradas. Indicadores probados contra la referencia de `bot/features.py` (RSI de Wilder, MACD, Bollinger, EMA, ATR y volatilidad en `frontend/src/logica.test.ts`). Métricas: acierto, factor de beneficio, caída máxima, Sharpe, Sortino, VaR y CVaR. Comisión real de cada par y deslizamiento en Paper y en los replays. Stop a 2 ATR y objetivo de +13 % más la comisión, fijados antes de entrar; tamaño por riesgo fijo con topes. Límites deterministas: pérdida diaria, caída máxima, compras por vela, pausa tras pérdida y botón para detener. |
| 3. Aprendizaje (ML / DL) | Objetivo: el rendimiento del día siguiente, que la regla convierte en señal con un umbral elegido en VA. Variables solo del pasado, escaladas con el entrenamiento. Partición por fecha (TR, VA y TE) y TE abierta una sola vez. Línea base: pronóstico cero, comprar y mantener y la regla sin LLM. Lineal y Ridge contra MLP y LSTM entrenadas en una GPU T4; ganó **Ridge en Bitcoin** y **LSTM en los otros 39** por tener el menor error en VA. Replays con comisiones (`research/replay.py`). |
| 4. IA como cerebro | Ollama local propone en JSON; un JSON inválido no opera. El motor de riesgo decide con reglas fijas y su veto manda: 62 propuestas rechazadas en vivo al 26 de noviembre y 75 al 2 de diciembre. La IA no envía órdenes ni cambia límites. Si Ollama falla, no abre posiciones y lo registra. Cada decisión guarda indicadores, propuesta, motivos y resultado (pestañas Mercado y Auditoría). |
| 5. Trading | Tesis de tendencia: compra cuando el modelo espera subida y el precio está arriba de la SMA 20. Entrada con condiciones medibles (spread, sin perseguir más de 1.5 ATR); salidas por stop, objetivo y stop móvil. Solo long, porque MEXC Spot no permite cortos. El replay corre el mismo agente y las mismas reglas con velas diarias; no reproduce el reflejo por segundo. |

Lista de verificación de la rúbrica: las claves no están en el repositorio ni en el navegador (escaneo de secretos antes de cada `git push`); el endpoint real de órdenes solo se usa con la cartera Real encendida a mano y dentro de sus topes, y ninguna ruta del panel manda órdenes a mano ni retira; ninguna decisión usa la vela en curso (el panel la muestra solo como lectura); toda compra lleva stop, objetivo y tamaño calculados antes de entrar (`bot/risk.py`); las métricas incluyen comisiones y deslizamiento; Ridge supera al pronóstico cero en VA; la IA no puede enviar órdenes ni saltar el riesgo; cada decisión se reconstruye desde la bitácora (`scripts/exportar_registros.py`).

## Estado al 2026-12-03

| Pieza | Estado |
| --- | --- |
| **Modelo de Bitcoin** | Ridge `t4-2026-11-12`, entrenado en una Tesla T4 y en operación desde el 13 de noviembre. TE abierta una sola vez |
| **Modelo de los otros 39** | LSTM `dev-cartera-2025-09-17-40`, de desarrollo, entrenada en CPU. Su versión en T4 queda como evidencia: resultado mixto en VA |
| **Paper** | 49,765.88 USDT (−0.47 %), 14 operaciones cerradas y 1 ganadora; sin compras desde el 12 de noviembre (observado) |
| **Real** | Lista y **apagada**. La clave pasó la prueba de MEXC el 27 de noviembre; se encendió unos minutos ese día y no envió ninguna orden porque Paper no tenía compras armadas. 0 órdenes reales |
| **Cartera** | 32 criptomonedas y 8 tokens de acciones, divisas y oro. DASH, XMR y BDX salieron porque MEXC los retiró |
| **Meta por operación** | +13 % más la comisión del par. Es un precio objetivo, no un 13 % neto asegurado: muchas operaciones cierran antes en el stop |
| **Configuración de hoy** | Sin validación en TE: solo simulación en VA y evidencia prospectiva en Paper |

## Versiones y avances

| Versión | Fecha | Avances |
| --- | --- | --- |
| 1.3 | 2026-12-03 | README completo con portada, gráficas generadas desde los datos del proyecto, los dos modelos por dentro, resultados al 2 de diciembre, preguntas y respuestas y glosario. |
| 1.2 | 2026-11-27 | Mercado como terminal: velas con bandas de Bollinger, cierres atípicos, SMA 20 y EMA 20; paneles de RSI, MACD, ATR y volatilidad con su nombre; cruz con fecha y valores en cada vela; rangos de 1 mes a todo el historial (desde 2019 en BTC); vela en curso al precio en vivo en 1 día, 5 min y 1 h; franja con los indicadores que usa el bot. CI en GitHub. |
| 1.1 | 2026-11-27 | Modelo de la cartera entrenado en una GPU Tesla T4 con su propio notebook; queda como evidencia porque su replay en VA fue mixto. Vista Real con el circuito de la orden (Paper → topes → MEXC Spot), las compras que alcanza el saldo y el resultado de la prueba de la clave junto a su botón. `replay.py --modelo-cartera` compara modelos sin tocar el activo. |
| 1.0 | 2026-11-26 | Cartera Real: repite en la cuenta Spot de MEXC lo que Paper ejecuta, con topes en USDT, modo sombra y confirmación escrita. Selector Paper / Real en la cabecera y vista Real con el mismo tablero que Paper: saldo de MEXC, activos de la cuenta y órdenes reales. |
| 0.9 | 2026-11-26 | Despertador antes del cierre diario. WLD entra en lugar de BDX. Auditoría de diseño: un control por dimensión en Mercado, fechas ISO, horas en 24 h y errores en español. |
| 0.8 | 2026-11-21 | Métricas de riesgo (Sharpe, Sortino, VaR y CVaR), RSI y Bollinger alineados con su definición, y modelos de investigación en CPU: redes recurrentes, autoencoders, generativos y Double DQN. |
| 0.7 | 2026-11-19 | RUNE entra en lugar de XMR. Repositorio público con historial limpio y escaneo de secretos antes de cada `git push`. |
| 0.6 | 2026-11-13 | Modelo entrenado en GPU Tesla T4 activo para BTC. Acciones, divisas y oro en la cartera. Meta de +13 % más la comisión del par. Filtro SMA20 mínimo. Par retirado por MEXC: pausa sin reintentos. |
| 0.5 | 2026-11-12 | Rediseño del panel como terminal financiera. Máquina del tiempo antes de comprar. Todas las salidas recorren el libro de órdenes. |
| 0.4 | 2026-11-08 | Métricas de operaciones cerradas, historial de compras en alta o en baja y horas locales en el panel. |
| 0.3 | 2026-11-06 | Cuenta MEXC en solo lectura, comisión real por par en la simulación y orden que espera en el libro. |
| 0.2 | 2026-11-05 | Cartera de 40 activos con cupos iguales, reflejo cada segundo, observatorio de calidad, contraseña del panel y arranque automático. |
| 0.1 | 2026-11-04 | Agente Paper de BTCUSDT: ingesta pública de MEXC con auditoría, modelo en NumPy igual a Keras, motor de riesgo determinista, Ollama local con gateway privado y panel en React. |

### Tecnologías y versiones

| Pieza | Versión | Para qué |
| --- | --- | --- |
| Python | 3.13.15 | Bot, API e investigación |
| FastAPI y Uvicorn | 0.162.0 y 0.54.0 | API local |
| NumPy, pandas y httpx | 2.5.4, 2.3.3 y 0.28.1 | Inferencia, datos y red |
| PyTorch, Keras y scikit-learn | 2.12.1+cpu, 3.15.1 y 1.9.1 | Investigación y entrenamiento en CPU |
| TensorFlow y Keras en Colab T4 | 2.21.0 y 3.13.2 | Modelos de BTC y de la cartera |
| Ollama y modelo local | 0.40.16, `qwen3:4b-instruct` | Propuestas y Asistente |
| React, TypeScript y Vite | 19.3.1, 5.9.3 y 7.3.7 | Panel |
| Node | 24.21.0 | Compilar el panel |
| SQLite | La de Python | Decisiones, órdenes y patrimonio |
| pytest y Vitest | 9.2.0 y 4.1.12 | Pruebas |

El panel solo depende de React: las gráficas de velas, líneas y constelaciones están hechas a mano en SVG y canvas (`frontend/src/graficos/`).

## Preguntas y respuestas

| Pregunta | Respuesta |
| --- | --- |
| **¿Cuáles son las entradas?** | Los últimos 20 rendimientos diarios. En la cartera, también la distancia a la SMA 20 y la volatilidad de 20 días: 60 números |
| **¿Cuáles son los activos?** | 40 de MEXC: 32 criptomonedas y 8 tokens de oro, divisas, índices y acciones |
| **¿Qué modelo se usó?** | Bitcoin: **Ridge**, una neurona lineal con α = 1000. Los otros 39: **LSTM** de 8 celdas con 3 semillas promediadas |
| **¿Por qué Ridge en Bitcoin y LSTM en lo demás?** | Porque tuvieron el menor error de validación en su caso: 0.0234659 contra 0.0235446 de la mejor LSTM en Bitcoin, y 0.0516053 contra 0.0519200 de la mejor Ridge en la cartera. Con 1,927 días ganó lo simple; con 50,076 ejemplos, la red chica |
| **¿Cuántas capas tiene?** | Ridge: entrada de 20 y una neurona de salida, sin capas ocultas. LSTM: una capa recurrente de 8 celdas y una neurona de salida |
| **¿Qué grado polinomial?** | Grado 1, lineal, en Bitcoin: los modelos no lineales no ganaron fuera de muestra. La LSTM es no lineal, sin grado polinomial |
| **¿Qué determina el modelo?** | El rendimiento esperado de mañana. Si supera 0.05 % en Bitcoin o 0.4 % en la cartera, hay señal |
| **¿Cuándo da la salida?** | Una vez al día, al cierre de las 00:00 UTC (18:00 en Ciudad de México), con velas cerradas |
| **¿Qué es el sesgo?** | b, lo que se suma al final de la recta (casi 0 en Bitcoin). También el error de un modelo muy simple, y el de usar datos del futuro. [Los tres](#redes-neuronales-y--mx--b-capas-grado-y-sesgo) |
| **¿Qué necesita para comprar?** | Señal, propuesta del LLM, visto bueno del riesgo y de la máquina del tiempo, precio arriba de la SMA 20, spread y libro sanos, y no perseguir el precio |
| **¿Y el MACD?** | Lo consulta el LLM y se grafica; no es regla de compra |
| **¿Cuánto compra? ¿Kelly?** | Lo que pierde 2 % del cupo si toca el stop a 2 ATR. Con 14 operaciones Kelly daría −1.42, y la muestra es muy chica para estimarlo: por eso el riesgo fijo |
| **¿Cuándo vende?** | Stop, objetivo de +13 % más la comisión o stop móvil, cada segundo; o al cierre, si el LLM lo propone y el riesgo acepta |
| **¿Por qué la T4?** | Entrena redes en paralelo: 24 redes en 682 s. Para operar no hace falta GPU |
| **¿Opera segundo a segundo?** | Decide una vez al día; entra y sale cada segundo con el libro de MEXC |
| **¿Y el dinero real?** | La cartera Real repite lo que Paper ejecuta, con topes, si la enciendes escribiendo `ACTIVAR REAL` |
| **¿Puede retirar mi dinero?** | No. La clave no lleva permiso de retiro y el código no conoce esa ruta |
| **¿Ganó dinero?** | No: −0.47 % en Paper, mientras la canasta perdía 15.1 %. La ventaja está en arriesgar poco y vetar, no en adivinar. [La lectura honesta](#por-qué-cayó-tan-poco) |
| **¿Qué pasa si se apaga la laptop?** | No decide ni vigila. Al volver recupera su estado y revisa los stops con el máximo y el mínimo de las velas perdidas |
| **¿Bitcoin y el dólar?** | Todo se mide en USDT, que vale cerca de 1 dólar; Bitcoin suele subir cuando el dólar se debilita |

## Glosario

<details>
<summary><b>50 términos, en una línea cada uno</b></summary>

| Término | Qué es |
| --- | --- |
| **Agente** | Programa que observa, decide y actúa solo. Aquí hay 40, uno por activo |
| **Ask y bid** | El precio más bajo al que alguien vende y el más alto al que alguien compra |
| **ATR** | Rango medio de movimiento diario. Mide cuánto se mueve el activo |
| **Bagging** | Promediar modelos entrenados con distinto azar para bajar la varianza |
| **Bollinger** | Bandas a dos desviaciones de la SMA 20 |
| **Caída máxima** | Lo más que bajó desde su mejor momento |
| **Canasta** | Comprar y mantener los mismos 40 activos con cupos iguales |
| **Capa oculta** | Neuronas entre la entrada y la salida |
| **Cupo** | Los 1,250 USDT virtuales de cada activo |
| **CVaR** | Pérdida media en los peores días |
| **Deslizamiento** | Lo que empeora el precio entre decidir y ejecutar |
| **Dirección acertada** | Porcentaje de días en que acertó si subía o bajaba |
| **EMA** | Media que da más peso a los días recientes |
| **Ensamble** | Varios modelos que se promedian |
| **Época** | Una vuelta completa a los datos de entrenamiento |
| **Exposición** | Parte del capital invertida |
| **Factor de beneficio** | Ganancias entre pérdidas. Arriba de 1 gana |
| **Grado** | El exponente más alto de un polinomio. Ridge es de grado 1 |
| **Kelly** | Fórmula que dice qué fracción apostar según el acierto y la razón ganancia entre pérdida |
| **Latencia** | Cuánto tarda en responder |
| **Libro de órdenes** | Las compras y ventas que esperan, con su precio y cantidad |
| **LSTM** | Red recurrente con memoria: decide qué recordar y qué olvidar |
| **MACD** | Diferencia entre dos medias exponenciales y su señal |
| **MAE** | Error absoluto medio |
| **Maker y taker** | La orden que espera en el libro y la que compra al instante |
| **MLP** | Red de capas densas, sin memoria |
| **Neurona** | Suma ponderada de entradas más un sesgo, con una función de activación |
| **Objetivo** | Precio al que se pone la venta con ganancia |
| **Paper** | Operar con dinero virtual y precios reales |
| **Parada temprana** | Dejar de entrenar cuando la validación ya no mejora |
| **Parámetro** | Cada número que el modelo aprende |
| **Pronóstico cero** | Decir que mañana no se mueve. Es la vara a vencer |
| **Punto base (pb)** | 0.01 % |
| **R** | Lo que se pierde si se toca el stop inicial. 2 R es ganar el doble |
| **R²** | Parte de la variación que el modelo explica. 0.0102 es 1.02 % |
| **Regularización** | Multa a los pesos grandes para no memorizar |
| **Replay** | Repetir la historia con el mismo agente y las mismas reglas |
| **Ridge** | Regresión lineal con regularización cuadrática (α) |
| **RMSE** | Raíz del error cuadrático medio. Castiga más los errores grandes |
| **RSI** | Fuerza de las subidas frente a las bajadas, de 0 a 100 |
| **Semilla** | Número que fija el azar para poder repetir un experimento |
| **Sharpe y Sortino** | Rendimiento por unidad de riesgo; Sortino solo cuenta los días malos |
| **SMA 20** | Media simple de 20 cierres |
| **Spread** | Distancia entre ask y bid |
| **Stop y stop móvil** | Precio de salida con pérdida; el móvil sube con el precio y nunca baja |
| **TR, VA y TE** | Entrenamiento, validación y prueba, separados por fecha |
| **Umbral** | Lo mínimo que debe pronosticar el modelo para dar señal |
| **USDT** | Moneda digital que vale cerca de un dólar |
| **VaR** | Pérdida que no se supera en 95 de cada 100 días |
| **Ventana expansiva** | Prueba que entrena con todo lo anterior y mide lo que sigue, varias veces |

</details>

## Estructura

```text
astrolabio/
├── bot/             cartera, reflejo, agente, riesgo, simulador, cartera Real, MEXC, gateway del LLM y API
├── frontend/        panel en React y TypeScript, con sus gráficas y 63 pruebas
├── research/        laboratorio, entrenamientos, replay, modelos avanzados y generadores de notebooks
├── notebooks/       entrenamiento en Colab T4: Bitcoin y la cartera
├── models/          modelos versionados: pesos, contrato, experimentos y evidencia de GPU
├── config/          activos, comisiones y límites de riesgo
├── data/            velas públicas originales y procesadas, con su auditoría
├── tests/           652 pruebas en 38 archivos
├── verificaciones/  17 comprobaciones del observatorio y de las salidas
├── scripts/         activos, comisiones, descargas, exportación, secretos y arranque automático
├── docs/            documentación técnica
├── assets/readme/   portada, gráficas e insignias de este README, con sus datos
└── .github/         CI
```

| Documento | De qué trata |
| --- | --- |
| [`SECURITY.md`](SECURITY.md) | Qué se protege, qué hacer si una clave se filtra y cómo avisar |
| [`docs/ORDEN_EN_ESPERA.md`](docs/ORDEN_EN_ESPERA.md) | La orden que espera en el libro, sin comisión |
| [`docs/OBSERVATORIO.md`](docs/OBSERVATORIO.md) | El observatorio de calidad |
| [`docs/RESULTADOS_INTRADIA.md`](docs/RESULTADOS_INTRADIA.md) | Estudio de 15 minutos |
| [`docs/LOGOS_ACTIVOS.md`](docs/LOGOS_ACTIVOS.md) | Los logos de los activos |
| [`AGENTS.md`](AGENTS.md) | Reglas del proyecto |

Las gráficas de este README salen de los archivos del proyecto: `models/`, `config/` y `assets/readme/datos.json`, sin red ni claves. Para regenerarlas:

```bash
.venv\Scripts\python scripts\graficas_readme.py
```

## Análisis final

- **Lo que logró (observado).** En cuatro semanas de Paper en vivo, con un mercado que cayó 16.4 %, Astrolabio perdió 0.47 % y su peor caída fue de 0.48 %. Cerró 14 operaciones con 1 ganadora: la mayoría salió por stop, que es lo que protege el capital.
- **Lo que no logró.** Ningún modelo superó con claridad al pronóstico cero, ni en Bitcoin ni en la cartera. La ventaja medible está en el riesgo (tamaño, stops, máquina del tiempo y topes), no en adivinar el precio. Sobre lo que sí invirtió perdió 13.5 %.
- **Lo que enseñaron los modelos.** Con pocos datos ganó el modelo más simple: 21 parámetros en Bitcoin. Con 26 veces más ejemplos, una red chica de 393 ya pudo ganar, por poco. Ningún modelo con más parámetros superó al elegido.
- **Disciplina.** La prueba final de Bitcoin se abrió una sola vez. La cartera entrenada en T4 rindió más en VA, pero no se activó porque también cayó más: la regla escrita antes del replay manda. Cada resultado se declara como propuesto, simulado, observado o validado.
- **Ingeniería.** 715 pruebas automáticas, dos entrenamientos en GPU T4, un radar que barre 40 activos cada segundo con 2.4 ms de latencia y una cartera Real que repite en MEXC lo que Paper ejecuta, con topes y sin rutas de retiro.
- **Siguiente paso (propuesto).** Probar la cartera Real en modo Sombra, juntar operaciones con la configuración de hoy antes de subir los topes y correr el bot en un equipo siempre encendido.

## Límites conocidos

- El rendimiento histórico no garantiza nada. El bot no promete ganancias ni da consejos de inversión.
- La cartera Real repite una estrategia que en Paper cerró 14 operaciones con 1 ganadora y −248.26 USDT: espera resultados parecidos y usa topes que puedas perder completos.
- La cartera Real no deja órdenes stop en MEXC: su stop es el de Paper y lo vigila el bot cada segundo. Con la laptop suspendida o apagada, una posición real queda sin stop.
- Las 14 operaciones son anteriores a la máquina del tiempo y al filtro SMA 20. La configuración de hoy todavía no tiene operaciones propias, ni validación en TE.
- La meta por operación, desde el 2026-11-13, es 13 % en los pares sin comisión y 13 % más la comisión en los demás (XRP a +13 %, la mayoría a +13.05 %, los de 0.08 % a +13.08 %). Es el precio al que se pone la venta, no una ganancia neta asegurada: muchas operaciones cierran antes en el stop. Tampoco garantiza que la cartera gane 13 %, y los resultados quedan lejos: VA +2.64 % con la meta y +2.87 % con el objetivo anterior en ATR (simulados), TE −0.61 % con la regla sin LLM (simulado, con la configuración anterior a la meta y al filtro) y Paper en vivo −0.47 % al 2 de diciembre (observado).
- El cerebro decide una vez al día: 20 días de decisiones en vivo tardan 20 días. Con 40 activos son 800 decisiones, pero no son independientes: las criptomonedas se mueven juntas.
- Las reglas de entrada en vivo (spread, no perseguir, cruce de SMA20 durante el día) no se pueden validar con historia por segundo: solo el Paper en vivo dirá cómo se comportan.
- El modelo de BTC se entrenó y se evaluó en la T4. Los otros 39 activos usan un modelo conjunto de desarrollo, entrenado en CPU: su versión de T4 dio un resultado mixto en VA y no se activó.
- Las acciones, divisas y oro (8 de los 40, desde el 2026-11-13) se operan sin validación propia: el modelo de la cartera solo vio criptomonedas. Ver [Acciones, divisas y oro](#acciones-divisas-y-oro-desde-el-2026-11-13).
- Elegir activos por el volumen de hoy introduce sesgo de supervivencia en cualquier evaluación del pasado.
- Si MEXC limita las consultas, el reflejo las espacia y lo avisa; mientras no haya precio fresco no opera.
- Corre en una laptop: suspendida o apagada, no decide ni vigila. Faltan las velas del 6, 7 y 20 de noviembre.
- Windows bloquea binarios recientes en esta laptop, así que `pandas` y `torch` quedan en versiones fijas.
