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

# A More Affordable Way to Get Around?

{(whoami|} Yusuf Ahmed
Yusuf.Ahmed.6@city.ac.uk{|whoami)}


## What would be the best manufacturer to buy from?

```elm {v}
priceByYear : Spec
priceByYear =
    let
        carData =
            dataFromUrl "car_listings_cleaned.csv"
                [ parse [ ( "year",foNum ),( "price",foNum ), ("mileage",foNum) ] ]

        trans =
            transform
                << aggregate
                    [ opAs opMean "price" "meanPrice"
                    ,opAs opCount "" "listings"
                    ]
                    [ "year","manufacturer" ]
                << filter (fiExpr "datum.listings >= 5")

        cfg =
            configure
                << configuration (coAxis [ axcoLabelFontSize 16, axcoTitleFontSize 16 ])
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])

        enc =
            encoding
                << position X
                    [ pName "year"
                    ,pQuant
                    ,pScale [ scZero False ]
                    ,pAxis [ axTitle "Vehicle model year",axFormat "d",axTickMinStep 1 ]
                    ]
                << position Y
                    [ pName "meanPrice"
                    ,pQuant
                    ,pScale [ scZero False ]
                    ,pAxis [ axTitle "Mean advertised price (£)" ]
                    ]
                << color
                    [ mName "manufacturer"
                    ,mTitle "Manufacturer"
                    ,mLegend [ leOrient loBottom,leDirection moHorizontal,leColumns 3 ]
                    ]
    in
    toVegaLite
        [ width 640,height (640/1.618),carData,trans [],enc [], cfg[] ,line [ maStrokeWidth 2,maInterpolate miMonotone,maPoint (pmMarker [ maSize 20 ])] ]
```

```elm {v}
priceByYear2 : Spec
priceByYear2 =
    let
        carData =
            dataFromUrl "car_listings_cleaned.csv"
                [ parse [ ( "year",foNum ),( "price",foNum ), ("mileage",foNum) ] ]

        trans =
            transform
                << aggregate
                    [ opAs opMean "price" "meanPrice",
                    opAs opMean "mileage" "meanMileage"
                    ,opAs opCount "" "listings"]
                    ["year","manufacturer" ]
                << filter (fiExpr "datum.listings >= 30")
        cfg =
            configure
                << configuration (coAxis [ axcoLabelFontSize 16, axcoTitleFontSize 16 ])
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])
        enc =
            encoding
                << position X
                    [ pName "meanMileage"
                    ,pQuant
                    ,pAxis [ axTitle "Vehicle model year" ]
                    ]
                << position Y
                    [ pName "meanPrice"
                    ,pQuant
                    ,pAxis [ axTitle "Mean Mileage (miles)" ]
                    ]
                << color
                    [ mName "manufacturer"
                    ,mTitle "Manufacturer"
                    ,mLegend [ leOrient loBottom,leDirection moHorizontal,leColumns 3 ]
                    ]
                << tooltips [ [ tName "manufacturer" ], [ tName "meanPrice", tQuant, tFormat ",.0f" ], [ tName "meanMileage", tQuant, tFormat ",.0f" ] ]
    in
    toVegaLite
        [ width 640,height (640/1.618),carData,trans [],enc [], cfg[] ,line [ maStrokeWidth 2,maInterpolate miMonotone,maPoint (pmMarker [ maSize 20 ])] ]
```

We can see from this visualisation that Vauxhall cars are the cheapest. But car prices seem to not be increasing at a linear rate. 

## How have young people's travel habits changed?

```elm {v}
youngPeopleModes : Spec
youngPeopleModes =
    let
        ntsData =
            dataFromUrl "nts_young_people_transport.csv"
                [ parse [ ( "year",foNum ),( "trips_per_person_per_year",foNum ) ] ]

        trans =
            transform
                -- drop the two sample-size rows,which are not travel modes
                << filter (fiExpr "indexof(datum.mode,'Unweighted') < 0")
                -- collapse 13 detailed modes into 6 readable groups
                << calculateAs
                    "datum.mode == 'Walk' ? 'Walk' : datum.mode == 'Pedal cycle' ? 'Cycle' : indexof(['Car or van driver','Car or van passenger'],datum.mode) >= 0 ? 'Car or van' : indexof(['Bus in London','Other local bus','Non-local bus'],datum.mode) >= 0 ? 'Bus' : indexof(['London Underground','Surface Rail'],datum.mode) >= 0 ? 'Rail' : 'Other'"
                    "modeGroup"
                << aggregate
                    [ opAs opSum "trips_per_person_per_year" "trips" ]
                    [ "year","age_group","modeGroup" ]

        cfg =
            configure
                << configuration (coAxis [ axcoLabelFontSize 16, axcoTitleFontSize 16 ])
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])

        enc =
            encoding
                << position X
                    [ pName "year"
                    ,pQuant
                    ,pScale [ scZero False ]
                    ,pAxis [ axTitle "Year",axFormat "d",axTickMinStep 1 ]
                    ]
                << position Y
                    [ pName "trips"
                    ,pQuant
                    ,pAxis [ axTitle "Trips per person per year" ]
                    ]
                << color
                    [ mName "modeGroup"
                    ,mTitle "Mode"
                    ,mLegend [ leOrient loBottom,leDirection moHorizontal,leColumns 6 ]
                    ]
                << column [ fName "age_group",fNominal,fHeader [ hdTitle "Age group" ] ]
                << tooltips
                    [ [ tName "age_group",tNominal ]
                    ,[ tName "year",tQuant ]
                    ,[ tName "modeGroup",tNominal ]
                    ,[ tName "trips",tQuant,tFormat ",.0f" ]
                    ]
                
    in
    toVegaLite
        [ width 330,
        height 300,
        ntsData,
        trans [],
        enc [],
        cfg[], 
        line [
            maStrokeWidth 2,
            maInterpolate miMonotone,
            maPoint(pmMarker [ maSize 20 ])]
        ]
```

_Key takeaways from this chart here._



## For first-time buyers, are there any production years or models to avoid?

```elm {v}
mileageByYear : Spec
mileageByYear =
    let
        carData =
            dataFromUrl "car_listings_cleaned.csv"
                [ parse [ ( "year", foNum ), ( "mileage", foNum ) ] ]

        trans =
            transform
                << filter (fiExpr "isValid(datum.mileage) && isValid(datum.year)")
                << aggregate
                    [ opAs opMean "mileage" "meanMileage"
                    , opAs opCount "" "listings"
                    ]
                    [ "year" ]
                << filter (fiExpr "datum.year >= 2000")
                << joinAggregate [ opAs opMax "meanMileage" "maxMileage" ] []
                << calculateAs
                    "datum.meanMileage == datum.maxMileage ? 'Highest' : 'Other'"
                    "highlight"

        cfg =
            configure
                << configuration (coAxis [ axcoLabelFontSize 16, axcoTitleFontSize 16 ])
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])

        enc =
            encoding
                << position X
                    [ pName "year"
                    , pOrdinal
                    , pAxis [ axTitle "Vehicle model year", axLabelAngle 0 ]
                    ]
                << position Y
                    [ pName "meanMileage"
                    , pQuant
                    , pScale [scZero True]
                    , pAxis [ axTitle "Mean mileage (miles)"]
                    ]
                << color
                    [ mName "highlight"
                    , mNominal
                    , mScale [ scDomain (doStrs [ "Highest", "Other" ])
                             , scRange (raStrs [ "#d95f02", "#9ecae1" ]) ]
                    , mLegend []
                    ]
                << tooltips
                    [ [ tName "year", tOrdinal ]
                    , [ tName "meanMileage", tQuant, tFormat "", tTitle "Mean mileage" ]
                    , [ tName "listings", tQuant, tTitle "Listings" ]
                    ]
    in
    toVegaLite
        [ width 640,
        height (640/1.618),
        carData,
        trans [],
        enc [],
        cfg[],
        bar [ maTooltip ttEncoding ]
        ]
```

We see that the older the car is, the more likely we are to see higher mileages. This is expected; the longer you own a car, the more likely you are to use it. Higher mileages may mean maintenance issues can occur. 


```elm {v}
mileageVauxhallModels : Spec
mileageVauxhallModels =
    let
        carData =
            dataFromUrl "car_listings_cleaned.csv"
                [ parse [ ( "year", foNum ), ( "price", foNum ), ( "mileage", foNum ) ] ]

        trans =
            transform
                << filter (fiExpr "datum.manufacturer == 'vauxhall' && datum.year >= 2000 && isValid(datum.price) && isValid(datum.mileage)")
                << aggregate
                    [ opAs opCount "" "listings"
                    , opAs opMean "price" "meanPrice"
                    , opAs opMean "mileage" "meanMileage"
                    ]
                    [ "year", "model" ]
                -- keep only models with enough listings overall
                << joinAggregate [ opAs opSum "listings" "modelTotal" ] [ wiGroupBy [ "model" ] ]
                << filter (fiExpr "datum.modelTotal >= 50")

        cfg =
            configure
                << configuration (coAxis [ axcoLabelFontSize 16, axcoTitleFontSize 16 ])
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])

        enc =
            encoding
                << position X
                    [ pName "year"
                    , pQuant
                    , pScale [ scZero False ]
                    , pAxis [ axTitle "Vehicle model year", axFormat "d", axTickMinStep 1, axGrid False ]
                    ]
                << position Y
                    [ pName "listings"
                    , pQuant
                    , pStack stCenter
                    , pAxis [ axTitle "Listings (centred)", axLabels False, axTicks False, axDomain False, axGrid False ]
                    ]
                << color
                    [ mName "model"
                    , mTitle "Vauxhall model"
                    , mLegend [ leOrient loRight ]
                    , mScale [scScheme "tableau20" []]
                    ]
                << tooltips
                    [ [ tName "model", tNominal ]
                    , [ tName "year", tQuant, tFormat "d" ]
                    , [ tName "listings", tQuant, tTitle "Listings" ]
                    , [ tName "meanPrice", tQuant, tFormat ",.0f", tTitle "Mean price (£)" ]
                    , [ tName "meanMileage", tQuant, tFormat ",.0f", tTitle "Mean mileage" ]
                    ]
    in
    toVegaLite
        [ width 640
        , height (640 / 1.618)
        , carData
        , trans []
        , enc []
        ,cfg[] 
        , layer
            [ asSpec [ area [ maInterpolate miMonotone ] ]
            , asSpec [ bar [ maOpacity 0, maSize 28, maTooltip ttEncoding ] ]
            ]
        ]
```



## How does fuel efficiency vary by fuel type and price?

_Visualisation 3 here._

_Key takeaways or insights from visualisation 3 here._

_Final wrap up here._

{(references|}

{|references)}
