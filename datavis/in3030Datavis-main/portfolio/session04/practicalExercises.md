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

# Session 4: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

{|task)}

Question 1

{(task|}

Remembering that data types can be classified into `Nominal`, `Ordinal` and `Quant`, which visual variables do you think are best suited to each of these measurement types? Complete the table below:

|     Visual variable | Suitable measurement types |
| ------------------: | -------------------------- |
|        _colour hue_ | Nominal      |
| _colour saturation_ | Ordinal, Quant  |
|  _colour lightness_ |Ordinal, Quant (numerical)  |
|       _orientation_ |Nominal, Ordinal, Quant     |
|  _shape_ |Nominal|
|_texture_ |Nominal, Ordinal, Quant|
|       _arrangement_ |Nominal (Non-ordered)  |
|_size_ |Nominal, Ordinal, Quant      |
|  _focus_ |Quant     |
|          _location_ | Nominal, Ordinal, Quant|

{|task)}



{(task|}

Complete the table below by giving ratings of 1 (weak), 2 (moderate) or 3 (strong) for each of the properties of each visual variable.

|     Visual variable | quantitative | orderable | selective | associative | dissociative |
| ------------------: | :----------: | :-------: | :-------: | :---------: | :----------: |
|        _colour hue_ |      1       |     1     |3     | 3| 3 |
| _colour saturation_ |2|3|1|3|1
|  _colour lightness_ |2|3|1|3|1|
|       _orientation_ |2|3|1|2|2|
|  _shape_ |1|3|2|3|3|
|_texture_ |1|1|2|3|2|
|       _arrangement_ |1|2|1|1|1|
|_size_ |3|3|3|2|2|
|  _focus_ |1|3|1|3|3|
|_location_ |3|3|3|3|3|

{|task)}

{(task|}

How much larger is the first circle than the second?

![circle area estimation](https://staff.city.ac.uk/~jwo/datavis2023b/session04/images/estimationCircles.png)

How much larger is the first rectangle than the second?

![bar area estimation](https://staff.city.ac.uk/~jwo/datavis2023b/session04/images/estimationBars.png)

Which of the two pairs of symbols did you find easier to compare? And why might this be so?

{|task)}

{(annotation|}

Twice as large for cirlce (2x larger for radius or height, but its hard to specify or know whether area is actually the focus. Area scales exponentially compared to radial length - pi*(r^2), which makes comparisons of circles harder, as its unknown which factor is being compared, area or radial length).

5x longer for the rectangle, or 5x larger area. For the rectangle, increase in length scales protionately with area, b*h, therefore there is no ambiguity - or it doesn't matter - which one the user uses to compare relative magnitude

{|annotation)}


{(task|}

What associations are implied by these arrangements of dots?

![proximity](https://staff.city.ac.uk/~jwo/datavis2023b/session04/images/gestaltProx.png)

_Adapted from Ware (2021) p.186._

{|task)}

{(annotation|}Its hard to tell any associations. The second grid of dots seems more sense in the y axis relative to its x axis. This is the reverse for the first grid of dots (x axis seems denser). I can' tell anything for the dots on the rightmost part.{|annotation)}


{(task|}Try changing the value of `scExponent` above from `1.0` (default) to `0.87` (Flannery) and then `0.7` (Stevens). What effect does this have on the chart? Does it help in magnitude estimation tasks? {|task)}

{(task|}Is scaling a circle area by raising it to the power other than 1 'cheating'? Which is more honest, to ensure the graphical size is consistently proportional to the magnitude of the data it represents, or to scale it so it is perceived as proportional to magnitude?{|task)}

{(annotation|}

In this task i Dont see much of a difference for the circles as there are too many to keep track of for relative changes between each circle's closest neighbour.

It is more honest to reduce the power than it is to increase. This is because it increases exponentially, therefore increases from 1 to 2 have very drastic effects (doubling the power) than 0 1 to 0.5 (halving the power). This can still be 'cheating' however it allows users clearer insight into the semantic meaning of the data with lower powers, rather than higher powers.


{|annotation)}


```elm {v}
vvTable =
    let
        table =
            """visualVariable,    q, o, s, a, d
               colour hue,        1, 1, 3, 3, 3
               colour saturation, 2, 3, 1, 1, 1
               colour lightness,  2, 3, 1, 1, 1
               orientation,       2, 3, 1, 1, 2
               shape,             1, 3, 2, 3, 3
               texture,           1, 1, 2, 3, 2
               arrangement,       1, 2, 1, 1, 1
               size,              3, 3, 3, 2, 2
               focus,             1, 3, 1, 3, 3
               location,          3, 3, 3, 3, 3"""
                |> fromCSV
                |> gather "property"
                    "rating"
                    [ ( "q", "quantitative" )
                    , ( "o", "orderable" )
                    , ( "s", "selectable" )
                    , ( "a", "associative" )
                    , ( "d", "dissociative" )
                    ]
    in
    dataFromColumns []
        << dataColumn "visualVariable" (table |> strColumn "visualVariable" |> strs)
        << dataColumn "property" (table |> strColumn "property" |> strs)
        << dataColumn "rating" (table |> numColumn "rating" |> nums)
```

```elm {l v}
summary : Spec
summary =
    let
        cfg = 
          configure
          << configuration (coAxis [axcoLabelAngle 0])
        enc =
            encoding
                << position X [ pName "visualVariable", pNominal]
                << position Y [ pName "property", pNominal]
                << color [ mName "rating", mNominal]
                << size [
                    mName "rating"
                    , mQuant
                    , mScale [ scRange (raNums [ 1 , 8100 ])]
                    , mLegend []
                ]
    in
    toVegaLite [ width 900, height 450, vvTable [], cfg [], enc [], circle [maSize 10] ]
```