---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml

elm:
  dependencies:
    gicentre/elm-vegalite: latest
---

@import "../../lectures/css/datavis.less"

```elm {l=hidden}
import VegaLite exposing (..)
```

<!-- Everything above this line should probably be left untouched. -->

# Session 4: Design Challenge — Gapminder

The charts below use the Gapminder health and income snapshot. Income and health are quantitative measures; country is nominal, and population is quantitative. I use position for comparisons between quantitative values.

## 1. Income and life expectancy

```elm {l v}
incomeHealth : Spec
incomeHealth =
    let
        data = dataFromUrl "https://vega.github.io/vega-lite/data/gapminder-health-income.csv"
        enc =
            encoding
                << position X [ pName "income", pQuant, pScale [ scZero False ] ]
                << position Y [ pName "health", pQuant, pScale [ scZero False ] ]
    in
    toVegaLite [ width 620, height 380, data [], enc [], circle [ maSize 55, maOpacity 0.65 ] ]
```

Position makes the overall association and outliers straightforward to see. The axes are truncated to the data range to show variation clearly; this makes the zero baseline unavailable, so the axis labels and scale should remain visible.

## 2. Add population as bubble size

```elm {l v}
incomeHealthPopulation : Spec
incomeHealthPopulation =
    let
        data = dataFromUrl "https://vega.github.io/vega-lite/data/gapminder-health-income.csv"
        enc =
            encoding
                << position X [ pName "income", pQuant, pScale [ scZero False ] ]
                << position Y [ pName "health", pQuant, pScale [ scZero False ] ]
                << size [ mName "population", mQuant, mScale [ scRange (raNums [ 12, 900 ]) ] ]
    in
    toVegaLite [ width 620, height 380, data [], enc [], circle [ maOpacity 0.48 ] ]
```

The bubble view adds a broad sense of where populous countries sit in the income–health relationship. It encodes population with area, but area is harder to compare accurately than position and large bubbles can hide smaller countries. The legend and partial transparency help, while the first chart remains better for precise comparisons.

## 3. Compare population with each outcome

```elm {l v}
populationHealth : Spec
populationHealth =
    let
        data = dataFromUrl "https://vega.github.io/vega-lite/data/gapminder-health-income.csv"
        enc =
            encoding
                << position X [ pName "population", pQuant, pScale [ scType scLog ] ]
                << position Y [ pName "health", pQuant, pScale [ scZero False ] ]
    in
    toVegaLite [ width 620, height 350, data [], enc [], point [ maSize 55, maOpacity 0.65 ] ]
```

```elm {l v}
populationIncome : Spec
populationIncome =
    let
        data = dataFromUrl "https://vega.github.io/vega-lite/data/gapminder-health-income.csv"
        enc =
            encoding
                << position X [ pName "population", pQuant, pScale [ scType scLog ] ]
                << position Y [ pName "income", pQuant, pScale [ scZero False ] ]
    in
    toVegaLite [ width 620, height 350, data [], enc [], point [ maSize 55, maOpacity 0.65 ] ]
```

Population spans a wide range, so a logarithmic horizontal scale lets both small and large countries be seen. Splitting health and income into separate views reduces the number of simultaneous encodings and makes each relationship easier to inspect. The log scale changes the visual spacing, so it must be labelled and interpreted as relative rather than equal absolute population differences.

## Evaluation

Position is the strongest channel here for comparing quantitative values and spotting trends. Size is useful for adding population context to a scatterplot, but it is weaker for estimating exact values and can cause overlap. Colour could distinguish country only if a meaningful grouping were available; assigning a unique hue to every country would be difficult to read. The paired population views make individual relationships easier to read, while the bubble chart is a compact overview. Flannery-style size adjustment could make bubbles feel more proportional, but it would complicate the size legend and would not solve occlusion, so I would keep ordinary area encoding and treat bubble size as approximate.
