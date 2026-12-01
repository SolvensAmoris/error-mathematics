# Caso histórico de Alejandría — DAG v1.0.1

**Estado:** grafo epistemológico de trabajo; no representa causalidad física ni cronología exhaustiva.  
**Hipótesis:** HYP-001. **Fuentes:** EVD-001.

## Reglas
1. Flechas sólidas: fuente → afirmación textual o consecuencia directa.
2. Flechas punteadas: compatibilidad, tensión, interpretación secundaria o dependencia; no equivalen a prueba.
3. Una fuente tardía no se convierte en testimonio contemporáneo por aparecer en el grafo.
4. «Reporta» no equivale a «confirma»; «compatible con» no equivale a «demuestra».
5. Separar 48 a. C. de 391/392 d. C.

## Grafo
```mermaid
flowchart TD
  subgraph P["FUENTES PRIMARIAS"]
    CA["César, BC III.111"]
    SE["Séneca, Tranq. 9.5"]
    DI["Dión Casio 42.38.2"]
    PL["Plutarco, Caesar 49.6"]
    TE["Tertuliano, Apol. 18.8"]
    O31["Orosio 6.15.31"]
    O32["Orosio 6.15.32"]
    AM["Amiano 22.16.13"]
    GE["Aulo Gelio 7.17.3"]
  end
  subgraph M["FUENTES MODERNAS"]
    RO22["Rohmann 2022"]
    RO20["Rohmann 2020, cap. 6.3"]
    SW["Swete 1914"]
    BA["Bagnall 2002"]
    EM["Enmienda editorial moderna: 400.000 en Séneca"]
  end
  subgraph T["AFIRMACIONES TEXTUALES"]
    T1["Incendio de naves/instalaciones portuarias"]
    T2["40.000 libros: lectura manuscrita de Séneca"]
    T2B["400.000: lectura enmendada, no manuscritos conservados"]
    T3["Almacenes de grano y libros; reserva de transmisión"]
    T4["Plutarco relaciona fuego y gran biblioteca"]
    T5["Bibliotecas de Ptolomeo exhibidas en Serapeo"]
    T6["400.000 libros en edificios próximos: Orosio"]
    T7["Armarios en templos vaciados en tiempo de Orosio"]
    T8["Orosio cuestiona otra biblioteca superviviente"]
    T9["700.000 volúmenes en tradición sobre Serapeo"]
  end
  subgraph I["INTERPRETACIONES"]
    I1["Pérdida parcial de libros en 48 a. C."]
    I2["Función de depósitos portuarios desconocida"]
    I3["Traslado de Septuaginta: tesis de Rohmann"]
    I4["Serapeo como colección sucesora: tesis de Rohmann"]
    I5["Destrucción de colección en 391: tesis de Rohmann"]
    I6["Museion pudo continuar hasta 391: Rohmann 2020"]
    I7["Declive gradual y destino incierto: Bagnall"]
    I8["Fiabilidad de Tertuliano cuestionada: Swete"]
  end
  subgraph H["HIPÓTESIS"]
    H1["H1 Continuidad institucional"]
    H2["H2 Traslado material sin continuidad administrativa"]
    H3["H3 Colección sucesora / continuidad funcional"]
    H4["H4 Atribución retrospectiva"]
  end
  subgraph E["ESTADOS PROVISIONALES"]
    E1["Incendio naval: atestiguado"]
    E2["Pérdida de libros en 48 a. C.: plausible"]
    E3["Destrucción total por César: no demostrada"]
    E4["Bibliotecas ptolemaicas en Serapeo: reportadas por Tertuliano"]
    E5["Continuidad institucional: abierta"]
    E6["Identidad de colección destruida en 391: abierta"]
  end
  CA --> T1
  SE --> T2
  DI --> T3
  PL --> T4
  TE --> T5
  O31 --> T6
  O32 --> T7
  O32 --> T8
  AM --> T9
  GE --> T9
  O31 -. "base textual de la enmienda" .-> EM
  EM -. "lectura editorial alternativa" .-> T2B
  T1 -.-> I1
  T2 -.-> I1
  T3 -.-> I2
  T4 -.-> I1
  T6 -.-> I1
  T5 -.-> I3
  RO22 -.-> I3
  RO22 -.-> I4
  RO22 -.-> I5
  RO20 -.-> I6
  SW -.-> I8
  BA -.-> I7
  T7 -. tensión .-> I5
  T8 -. tensión .-> I4
  I3 -. compatible con .-> H2
  I4 -. compatible con .-> H1
  I4 -. compatible con .-> H3
  I5 -. no determina identidad .-> H4
  I6 -. complica .-> H4
  T1 --> E1
  I1 --> E2
  E2 -. no implica .-> E3
  T5 --> E4
  H1 -.-> E5
  H2 -.-> E5
  H3 -.-> E5
  H4 -.-> E6
```

## Advertencia 40.000 / 400.000
La lectura manuscrita conservada de Séneca es *quadraginta milia* (40.000). La cifra de 400.000 aplicada a Séneca es una enmienda editorial moderna basada en Orosio 6.15.31, no una variante manuscrita conservada. Por ello, el grafo distingue el texto de Séneca, el texto de Orosio y la intervención editorial. No cuenta la cifra enmendada como corroboración independiente.

## Lectura
El grafo no respalda una única «Biblioteca» que atraviesa intacta los siglos. Hay conjuntos de afirmaciones de alcance distinto: incendio portuario, libros en edificios próximos, bibliotecas de Ptolomeo exhibidas en el Serapeo, armarios vaciados en templos y cifras transmitidas por autores tardíos. El vínculo entre esos conjuntos depende de inferencias historiográficas.

La pregunta no se resuelve eligiendo entre «César» y «cristianos». Hay que identificar qué colección, edificio, institución y episodio sostiene cada fuente, y qué conectores permiten pasar de uno a otro.

## Cambios frente a v4
- Se distingue fuente primaria de fuente historiográfica.
- Se incorpora Rohmann 2020, que complica la lectura Museo/Serapeo.
- Se registra la tensión de Orosio 6.15.32 sin convertirla en refutación automática.
- La reserva de Swete se marca como evaluación secundaria pendiente de cotejo exacto.
- Se separa la lectura manuscrita de Séneca (40.000), Orosio (400.000) y la enmienda editorial moderna a Séneca.
- Las hipótesis institucionales no se mezclan con lecturas alternativas de Amiano.
