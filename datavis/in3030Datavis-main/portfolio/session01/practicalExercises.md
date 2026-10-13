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

        

        enc =
            encoding
                << position X [ pName "Date", pTemporal ]
                << position Y [ pName "Percent", pQuant ]
                << color [mName "Answer", mNominal]
    in
    toVegaLite [
      width 640
      , data []
      , enc []
      , area [] ]
    
```
```markdown
The reasoning behind the graph is to not just show percent change, but the change in each group
with respect to the other groups. Due to what news articles describe as misinformation, we see that
the Brexit Stay Out is the largest group initially. However, we see that as time progresses, the economic
effects of Brexit are felt by the general public. This causes people to decice to eventually choose join.
We see that people are confused with Brexit, as there is a massive surge to no answer/don't know later in
the year of 2020, with people eventually joining Join, even if they did first migrate to Stay out from
no answer/don't know (This can be seen at Apr 2022).

I chose to show all 3 values, as some in favour of Brexit would state 50% Join means the reaminder want to
leave, however, we see the remaining 50% at the end of the time on the graph shows that majority want to
Join.

Overall, we see that the for some reason the general public as a wholeity want to Join the EU, or
rejoin the EU. We could make the assumption that for socioeconomic reasons, many want to rejoin,
especially as we hear about increasing unemployment rates over time. However, it isn't certain without any
voting reasoning collected.
```


## Q.6 Design Challenge

_Add a link to a photo of your design sketch._
