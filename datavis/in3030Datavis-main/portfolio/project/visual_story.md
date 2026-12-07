---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/project.yml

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

# Your Story Title Here

{(whoami|} {|whoami)}


## How do advertised prices vary with model year across manufacturers?


```elm {v}
priceByYear : Spec
priceByYear =
    let
        data =
            dataFromUrl "car_listings_cleaned.csv"
                [ parse [ ( "year", foDate "%Y" ), ( "price", foNum ), ( "mileage", foNum ) ] ]

        trans =
            transform
                << aggregate
                    [ opAs opMean "price" "meanPrice"
                    , opAs opCount "" "listings"]
                    [ "year", "manufacturer" ]
                << filter (fiExpr "datum.listings >= 5")


        enc =
            encoding
                << position X
                    [ pName "year"
                    , pTemporal
                    , pAxis [ axTitle "Vehicle model year", axTickMinStep 1 ]
                    ]
                << position Y
                    [ pName "price"
                    , pQuant
                    , pScale [ scZero False ]
                    , pAxis [ axTitle "Advertised price (£)" ]
                    ]
                << color
                    [ mName "manufacturer"
                    , mTitle "Manufacturer"
                    , mLegend [ leOrient loBottom, leDirection moHorizontal, leColumns 3 ]
                    ,mScale [ scScheme "category10" [] ]
                    ]
                << tooltips
                    [ [ tName "manufacturer" ]
                    , [ tName "year", tQuant ]
                    , [ tName "model" ]
                    , [ tName "price", tQuant ]
                    , [ tName "mileage", tQuant ]
                    , [ tName "fuelType" ]
                    ]
    
    in
    toVegaLite [ width 1000, height 618, data, trans [], enc [], line [ maStrokeWidth 2, maInterpolate miMonotone, maPoint (pmMarker [ maSize 20 ])] ]
```



## How does mileage relate to advertised price?

_Visualisation 2 here._

_key takeaways or insights from visualisation 2 here._

## Third Research Question here

_Visualisation 3 here._

_key takeaways or insights from visualisation 3 here._

_Final wrap up here._

{(references|}

{|references)}
