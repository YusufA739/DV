---
id: litvis

narrative-schemas:
  - ../../../lectures/narrative-schemas/teaching.yml

elm:
  dependencies:
    gicentre/elm-vegalite: latest
    gicentre/tidy: latest
---

@import "../../../lectures/css/datavis.less"

```elm {l=hidden}
import Tidy exposing (..)
import VegaLite exposing (..)
```

<!-- Everything above this line should probably be left untouched. -->

# Session 6: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

### 2. Direct and Indirect Interaction

#### 2.1 Direct Interaction

| Advantages | Disadvantages |
| :--- | :--- |
| Selecting a mark directly is immediate and keeps attention on the data being explored. | Marks can be hard to select when they overlap or are densely packed. |
| A drag selection can select a spatial or numeric range without requiring a separate control. | Direct manipulation can be difficult for users with limited mouse control or on small touch screens. |
| The chart itself provides feedback about what has been selected. | Users may not know which values are selectable or how to make a selection. |

#### 2.2 Indirect Interaction

| Advantages | Disadvantages |
| :--- | :--- |
| Menus, sliders and buttons make available choices visible and can make precise values easier to enter. | Controls take up space and can draw attention away from the visualization. |
| Controls can filter or select values that are difficult to target directly, such as a crime type. | Users may need to move between a control and the chart, making the interaction less immediate. |
| Controls support repeatable choices and can be easier to use with a keyboard or assistive technology. | A long list of choices can be cumbersome, and users may not understand the effect until they see the chart update. |

### 3. Data Challenge: Interacting With a Larger Crime Dataset

This chart uses the unaggregated West Midlands crime data. Choose a crime type from the drop-down menu to compare monthly reported crimes across neighbourhood policing units (NPUs). Hover over a line to highlight that NPU across the chart; the highlight clears when the pointer leaves the line. The tooltip provides the NPU, month, reported count, z-score and run length.

```elm {l}
westMidsCrimeData : Data
westMidsCrimeData =
    dataFromUrl "https://gicentre.github.io/data/westMidlands/westMidsCrimesShort.tsv" []
```

```elm {l v interactive}
crimeChallenge : Spec
crimeChallenge =
    let
        crimeTypeParam =
            params
                << param "crimeType"
                    [ paValue (str "Anti-social behaviour")
                    , paBind
                        (ipSelect
                            [ inName "Crime type: "
                            , inOptions
                                [ "Anti-social behaviour"
                                , "Burglary"
                                , "Criminal damage and arson"
                                , "Drugs"
                                , "Robbery"
                                , "Vehicle crime"
                                ]
                            ]
                        )
                    ]

        hoverParam =
            params
                << param "npuSelection"
                    [ paSelect sePoint
                        [ seOn "mouseover"
                        , seToggle tpFalse
                        , seClear "mouseout"
                        , seFields [ "NPU" ]
                        ]
                    ]

        trans =
            transform
                << filter (fiExpr "datum.crimeType == crimeType")

        hoverEnc =
            encoding
                << position X [ pName "month", pTemporal ]
                << position Y [ pName "reportedCrimes", pQuant ]
                << detail [ dName "NPU" ]
                << order [ oName "month" ]
                << color
                    [ mCondition (prParamEmpty "npuSelection")
                        [ mStr "colour20" ]
                        [ mStr "firebrick" ]
                    ]

        enc =
            encoding
                << position X [ pName "month", pTemporal, pAxis [ axTitle "Month" ] ]
                << position Y [ pName "reportedCrimes", pQuant, pAxis [ axTitle "Reported crimes" ] ]
                << detail [ dName "NPU" ]
                << order [ oName "month" ]
                << color
                    [ mCondition (prParamEmpty "npuSelection")
                        [ mStr "firebrick" ]
                        [ mStr "lightgrey" ]
                    ]
                << opacity
                    [ mCondition (prParamEmpty "npuSelection")
                        [ mNum 1 ]
                        [ mNum 0.12 ]
                    ]
                << tooltips
                    [ [ tName "NPU" ]
                    , [ tName "month", tTemporal ]
                    , [ tName "reportedCrimes", tTitle "Reported crimes" ]
                    , [ tName "zScore", tTitle "Z-score" ]
                    , [ tName "runs", tTitle "Consecutive months from average" ]
                    ]
    in
    toVegaLite
        [ width 560
        , height 360
        , westMidsCrimeData
        , crimeTypeParam []
        , trans []
        , layer
            [ asSpec [ hoverParam [], hoverEnc [], line [ maStroke "transparent", maStrokeWidth 12 ] ]
            , asSpec [ enc [], line [] ]
            ]
        ]
```

The drop-down is indirect interaction: it filters the dataset by `crimeType`. Hovering over a line is direct interaction: the hover selection is projected onto `NPU`, so the whole NPU series is highlighted. This supports overview and filtering across all 174 NPUs, with details available on hover. Since many lines can overlap, selecting a particular NPU may still be difficult; a searchable NPU selector or a coordinated map view could improve that.

{|task)}
