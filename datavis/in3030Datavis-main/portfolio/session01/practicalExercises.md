---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml

elm:
  dependencies:
    gicentre/elm-vegalite: latest
    gicentre/tidy: latest
---

@import "../../lectures/css/datavis.less"

```elm {l=hidden}
import Tidy exposing (..)
import VegaLite exposing (..)
```

<!-- Everything above this line should probably be left untouched. -->

# Session 1: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

{|task)}

## Q.2 Datavis Evaluation

_Add your 5-point critique here (see Q.2 of the session 1 practical exercises)._

## Q.3 Bicycle Hires Visualization

```elm {v}
bikehireBarchart : Spec
bikehireBarchart =
    let
        data =
            dataFromUrl "https://gicentre.github.io/data/bicycleHiresLondon.csv"

        enc =
            encoding
                << position X [ pName "Month", pTemporal ]
                << position Y [ pName "NumberOfHires", pQuant ]
    in
    toVegaLite [ width 640, data [], enc [], bar [] ]
```

## Q.4 Creating a Scatterplot

```elm {v}
bikehireScatterChart : Spec
bikehireScatterChart =
    let
        data =
            dataFromUrl "https://gicentre.github.io/data/bicycleHiresLondon.csv"

        enc =
            encoding
                << position X [ pName "AvHireTime", pQuant ]
                << position Y [ pName "NumberOfHires", pQuant ]
    in
    toVegaLite [ width 640, data [], enc [], circle [] ]
```

## Q.5 Data Challenge

```elm {v}
brexitExit : Spec
brexitExit =
    let
        data =
            dataFromUrl "https://gicentre.github.io/data/euPolls3.json"

        trans = transform << filter (fiEqual "Answer" (str "Join"))

        enc =
            encoding
                << position X [ pName "Date", pTemporal ]
                << position Y [ pName "Percent", pQuant ]
    in
    toVegaLite [
      width 640
      , data []
      , enc []
      , trans []
      , area [] ]
    
```

## Q.6 Design Challenge

_Add a link to a photo of your design sketch._
