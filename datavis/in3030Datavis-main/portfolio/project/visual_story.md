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


## How have young people's travel habits changed?

Driving is one of the most common forms of travel within one's own country. In Europe, you can even freely drive between a dozen or so countries. So why are we seeing the push away from cars and the pull towards public transport and other alternate travel types?

Well, for starters fuel prices have been on an upwards trend and this trend is predicted to hold for the near-future. Having an affordable and flexible way to travel, that is versatile would help many young people.

```elm {v interactive}
fuelPrices : Spec
fuelPrices =
    let
        fuelData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/fuel_prices_merged.csv"
                [ parse [ ( "date", foDate "%Y-%m-%d" ), ( "petrol", foNum ), ( "diesel", foNum ) ] ]

        trans =
            transform
                << foldAs [ "petrol", "diesel" ] "fuel" "price"

        enc =
            encoding
                << position X
                    [ pName "date"
                    , pTemporal
                    , pAxis [ axTitle "", axFormat "%Y" ]
                    ]
                << position Y
                    [ pName "price"
                    , pQuant
                    , pScale [ scZero False ]
                    , pAxis [ axTitle "Pump price (pence per litre)" ]
                    ]
                << color
                    [ mName "fuel"
                    , mTitle "Fuel"
                    , mLegend [ leOrient loTop ]
                    ]
                << tooltips
                    [ [ tName "date", tTemporal, tFormat "%d %b %Y" ]
                    , [ tName "fuel", tNominal ]
                    , [ tName "price", tQuant, tFormat ".1f" ]
                    ]
    in
    toVegaLite
        [ width 650
        , height 320
        , fuelData
        , trans []
        , enc []
        , line [ maStrokeWidth 2 ]
        ]
```

Weekly UK average pump prices for unleaded petrol and diesel. Hover over a line to see the week's price.

Having a car is not just for socialising, it is also a tool - for example workers in trades would have easy storage and transport of tools, in the back of a van. That wouldn't be feasible to carry on the tube or busses. Buses have to take a predetermined route and cannot take you to a specific street, either.

It eases portability of oneself and their belongings. Grocery shopping would be detrimental if having to carry and manage shopping on a bus, and transport is not cleaned often. It's not as hygenic as your car, where you can clean it as often as you want.

Many people's social lives took a hit during lockdown. If you don't have the option to travel on your own time, it reduces the number of opportunities available to you. 


Let's see how people are starting to travel now for younger demographics.


```elm {v interactive}
youngPeopleModes : Spec
youngPeopleModes =
    let
        ntsData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/nts_young_people_transport.csv"
                [ parse [ ( "year",foNum ),( "trips_per_person_per_year",foNum ) ] ]

        trans =
            transform
                << filter (fiExpr "indexof(datum.mode,'Unweighted') < 0")
                << filter (fiExpr "datum.year < 2026")
                << calculateAs
                    "datum.mode == 'Walk' ? 'Walk' : datum.mode == 'Pedal cycle' ? 'Cycle' : indexof(['Car or van driver','Car or van passenger'],datum.mode) >= 0 ? 'Car or van' : indexof(['Bus in London','Other local bus','Non-local bus'],datum.mode) >= 0 ? 'Bus' : indexof(['London Underground','Surface Rail'],datum.mode) >= 0 ? 'Rail' : 'Other'"
                    "modeGroup"
                << aggregate
                    [ opAs opSum "trips_per_person_per_year" "trips" ]
                    [ "year","age_group","modeGroup" ]

        cfg =
            configure
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])
                << configuration (coView [vicoStroke Nothing])
                << configuration ((coAxis [
                    axcoDomain False,
                    axcoGrid False,
                    axcoLabels True,
                    axcoTicks False,
                    axcoLabelFontSize 16,
                    axcoTitleFontSize 16
                ]))

        enc =
            encoding
                << position X
                    [ pName "year"
                    ,pQuant
                    ,pScale [ scZero False ]
                    ,pAxis [ axTitle "Year",axFormat "d",axTickMinStep 1, axLabelAngle 45 , axValues( nums [2002, 2006, 2010, 2014 , 2018, 2022] )]
                    ]
                << position Y
                    [ pName "trips"
                    ,pQuant
                    , pStack stCenter
                    ,pAxis [ axTitle "Trips\nper person\nper year", axTitleAngle 0, 
                    axTitlePadding 10, axValues( nums [] )
                    ]
                    ]
                << color
                    [ mName "modeGroup"
                    ,mTitle "Mode"
                    ,mLegend [ leOrient loBottom,leDirection moHorizontal,leColumns 6 ]
                    ]
                << column [ fName "age_group",fNominal,fHeader [ hdTitle "Young People Travelling", hdTitleFontSize 16] ]
                << tooltips
                    [
                        [ tName "age_group", tNominal ],
                        [ tName "year", tQuant ],
                        [ tName "modeGroup", tNominal ],
                        [ tName "trips", tQuant, tFormat ",.0f" ]
                    ]
                
    in
    toVegaLite
        [ width 330,
        height 300,
        ntsData,
        trans [],
        enc [],
        cfg[], 
        area [maInterpolate miMonotone]
        ]
```


It seems that people are indeed taking less trips than they did a decade or two ago, before the pandemic occured. We can see that the older group of the younger demographic are also affected, but we can see it is less than the younger of this demographic shown. This could indicate that the newer people joining the age group are not travelling as much as the older people from the early 2000s, when they were of the same age. If we look between 2002 and 2006, there does seem to be a decent amount of travelling, and after this range, we see decreasing trends across all modes of transport.


So we know young people are not travelling as often. Can we really pin this wholly on the economy though?

#

## If I were a young person buying a car, who do I purchase my first car from?

```elm {v interactive}
priceByYear : Spec
priceByYear =
    let
        carData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/car_listings_cleaned.csv"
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
                << position X [ pName "year", pOrdinal, pAxis [ axTitle "Vehicle model year", axLabelAngle 45 ] ]
                << position Y
                    [ pName "manufacturer"
                    , pNominal
                    , pSort [ soByField "meanPrice" opMean, soDescending ]
                    , pAxis [ axTitle "" ]
                    ]
                << color
                    [ mName "meanPrice"
                    , mQuant
                    , mTitle "Mean price (£)"
                    , mScale [ scType scLog, scScheme "inferno" [] ]
                    , mLegend
                    [ leOrient loBottom
                    , leDirection moHorizontal
                    , leGradientLength 560
                    , leGradientThickness 20
                    , leFormat ",.0f"
                    , leValues (nums [ 2000, 5000, 10000, 20000, 35000 ])
                    ]
                    ]
                << tooltips
                    [ [ tName "manufacturer" ]
                    , [ tName "year", tQuant ]
                    , [ tName "meanPrice", tQuant, tFormat ",.0f" ]
                    , [ tName "listings", tQuant ]
                    ]
    in
    toVegaLite
        [ width 640,height (640/1.618),carData,trans [],enc [], cfg[] ,rect [] ]
```

Vauxhall seems to have the one of the lowest pricings for a wide range of years, with the darkest colours overall. They're beaten by Hyundi for a year (2007, darker colour) and Skoda for only two years (2009 and 2010, again, a darker colour), from 2000 to 2020. But, this isn't the full picture, we can't assume Vauxhall is the best beacause they are the cheapest. Most of the time, cheaper isn't always better. We could be trading lower upfront costs for future long-term burden (long-term costs in maintenance and part replacement).

Mileage can sometimes be a good gauge of usage from previous owner - how much wear and tear a car has gone through before it comes into your hands.

Lets see if Vauxhall cars are sold after they've been used heavily, or if they're not used as much as others.

```elm {v}
priceByYear2 : Spec
priceByYear2 =
    let
        carData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/car_listings_cleaned.csv"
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
                    ,pAxis [ axTitle "Mean Mileage (miles)" ]
                    ]
                << position Y
                    [ pName "meanPrice"
                    ,pQuant
                    ,pAxis [ axTitle "Mean Price (£)" ]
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

So Vauxhall not only have the cheapest prices, but they also have the lowest mileages for a given price range. This could indicate better longevity, as cars usually require more work to be done as they age, from standard wear and tear (parts like the drive belt wearing out), to accidents or other damage that can permanently affect its performance over the coming years




## For first-time buyers, are there any production years to avoid?

```elm {v}
mileageByYear : Spec
mileageByYear =
    let
        carData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/car_listings_cleaned.csv"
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
                << configuration (coAxis [ axcoLabelFontSize 12, axcoTitleFontSize 16 ])
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])

        enc =
            encoding
                << position X
                    [ pName "year"
                    , pOrdinal
                    , pAxis [ axTitle "Vehicle model year", axLabelAngle 0, axFormat "d"]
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
                             , scRange (raStrs [ "#cf4343", "#7499c4" ]) ]
                    , mLegend []
                    ]
    in
    toVegaLite
        [ width 640,
        height (640/1.618),
        carData,
        trans [],
        enc [],
        cfg[],
        bar [ ]
        ]
```

We see that the older the car is, the more likely we are to see higher mileages. This is expected; the longer you own a car, the more likely you are to use it. Higher mileages may mean maintenance issues can occur. It could also mean that the cars which were treated poorly were scrapped due to repair costs, so we could be seeing cars that have been taken care of by their owners.

So, we have to avoid 2004 and everything around that general year so give or take 10 years (2014 has an average mileage below 50k)

Can we do this? Is it actually feasible to find cheap 2014 Vauxhalls, with low mileage?

Lets see below:

```elm {v}
mileageVauxhallModels : Spec
mileageVauxhallModels =
    let
        carData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/car_listings_cleaned.csv"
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
                    , pAxis [ axTitle "", axLabels False, axTicks False, axDomain False, axGrid False ]
                    ]
                << color
                    [ mName "model"
                    , mTitle "Vauxhall model"
                    , mLegend [ leOrient loRight, leLabelLimit 200]
                    , mScale [scScheme "tableau20" []]
                    ]
    in
    toVegaLite
        [ width 640
        , height (640 / 1.618)
        , carData
        , trans []
        , enc []
        , cfg []
        , bar []
        ]
```

```elm {v interactive}
modelRadar : Spec
modelRadar =
    let
        modelNames =
            [ "Astra", "Corsa", "Insignia", "Mokka X" ]

        modelColours =
            [ "#E69F00", "#0072B2", "#009E73", "#CC79A7" ]

        carData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/car_listings_cleaned.csv"
                [ parse
                    [ ( "year", foNum )
                    , ( "price", foNum )
                    , ( "mileage", foNum )
                    , ( "tax", foNum )
                    , ( "mpg", foNum )
                    , ( "engineSize", foNum )
                    ]
                ]

        -- Seven axes in clockwise order; the first is repeated to close each shape
        axisKeys =
            [ "n_price", "n_mileage", "n_mpg", "n_year", "n_engineSize", "n_tax", "n_diesel", "n_priceClose" ]

        axisNames =
            [ "Price", "Mileage", "MPG", "Model year", "Engine size", "Road tax", "Diesel (1) / Petrol (0)", "Price" ]

        asArray items =
            "['" ++ String.join "','" items ++ "']"

        angleStep =
            360 / 7

        rangeOps =
            List.concatMap
                (\f -> [ opAs opMin f ("min_" ++ f), opAs opMax f ("max_" ++ f) ])
                [ "price", "mileage", "mpg", "year", "engineSize", "tax" ]

        normalise f =
            calculateAs
                ("(datum." ++ f ++ " - datum.min_" ++ f ++ ") / (datum.max_" ++ f ++ " - datum.min_" ++ f ++ ")")
                ("n_" ++ f)

        trans =
            transform
                << calculateAs "trim(datum.model)" "modelName"
                << filter (fiExpr ("datum.manufacturer == 'vauxhall' && indexof(" ++ asArray modelNames ++ ", datum.modelName) >= 0 && datum.engineSize > 0 && datum.mpg > 0 && isValid(datum.price) && isValid(datum.mileage)"))
                -- every value is scaled against the listings of its own model
                << joinAggregate rangeOps [ wiGroupBy [ "modelName" ] ]
                << normalise "price"
                << normalise "mileage"
                << normalise "mpg"
                << normalise "year"
                << normalise "engineSize"
                << normalise "tax"
                << calculateAs "datum.fuelType == 'Diesel' ? 1 : 0" "n_diesel"
                -- candidates: after 2014 and priced at or below the model's median
                << filter (fiExpr "datum.year > 2014")
                << joinAggregate [ opAs opMedian "price" "medPrice" ] [ wiGroupBy [ "modelName" ] ]
                << filter (fiExpr "datum.price <= datum.medPrice")
                -- best value: economical and recent, but cheap and low mileage
                << calculateAs "datum.n_mileage" "score"
                << window [ ( [ wiOp woRowNumber ], "pickRank" ) ] [ wiGroupBy [ "modelName" ], wiSort [ wiDescending "score", wiAscending "price" ] ]
                << filter (fiExpr "datum.pickRank == 1")
                << calculateAs "datum.n_price" "n_priceClose"
                << foldAs axisKeys "axis" "value"
                << calculateAs ("indexof(" ++ asArray axisKeys ++ ", datum.axis)") "idx"
                << calculateAs ("(datum.idx - 3) * " ++ String.fromFloat angleStep) "theta"
                << calculateAs "-90 + 30 * datum.value" "lat"
                << calculateAs (asArray axisNames ++ "[datum.idx]") "axisLabel"

        posEnc =
            encoding
                << position Longitude [ pName "theta", pQuant ]
                << position Latitude [ pName "lat", pQuant ]
                << color
                    [ mName "modelName"
                    , mNominal
                    , mTitle "Vauxhall model"
                    , mScale [ scDomain (doStrs modelNames), scRange (raStrs modelColours) ]
                    , mLegend [ leOrient loBottom, leDirection moHorizontal ]
                    ]

        axesSpec =
            asSpec
                [ graticule [ grStep ( angleStep, 7.5 ), grExtent ( -180, -59.999 ) ( 180, -90 ) ]
                , geoshape [ maColor "black", maFilled False, maStrokeWidth 0.3 ]
                ]

        lineSpec =
            asSpec [ carData, trans [], posEnc [], line [ maStrokeWidth 3, maOpacity 0.9 ] ]

        pointSpec =
            asSpec
                [ carData
                , trans []
                , (posEnc
                    << tooltips
                        [ [ tName "modelName", tNominal, tTitle "Model" ]
                        , [ tName "axisLabel", tNominal, tTitle "Axis" ]
                        , [ tName "value", tQuant, tTitle "Relative to model (0 to 1)", tFormat ".2f" ]
                        , [ tName "price", tQuant, tTitle "Price (£)", tFormat ",.0f" ]
                        , [ tName "mileage", tQuant, tTitle "Mileage", tFormat ",.0f" ]
                        , [ tName "mpg", tQuant, tTitle "MPG", tFormat ".1f" ]
                        , [ tName "year", tQuant, tTitle "Model year", tFormat "d" ]
                        , [ tName "engineSize", tQuant, tTitle "Engine (L)", tFormat ".1f" ]
                        , [ tName "tax", tQuant, tTitle "Road tax (£)", tFormat ",.0f" ]
                        , [ tName "fuelType", tNominal, tTitle "Fuel" ]
                        ]
                  )
                    []
                , point [ maFilled True, maSize 60, maOpacity 1 ]
                ]

        labelData =
            dataFromColumns []
                << dataColumn "theta" (nums (List.indexedMap (\k _ -> toFloat (k - 3) * angleStep) (List.take 7 axisNames)))
                << dataColumn "lat" (nums (List.map (always -55) (List.take 7 axisNames)))
                << dataColumn "label" (strs (List.take 7 axisNames))

        labelEnc =
            encoding
                << position Longitude [ pName "theta", pQuant ]
                << position Latitude [ pName "lat", pQuant ]
                << text [ tName "label", tNominal ]

        labelSpec =
            asSpec [ labelData [], labelEnc [], textMark [ maFontSize 13 ] ]

        cfg =
            configure
                << configuration (coView [ vicoStroke Nothing ])
                << configuration (coLegend [ lecoLabelFontSize 14, lecoTitleFontSize 14 ])
    in
    toVegaLite
        [ title "Best Picks From Each Vauxhall Model"
            [ tiFontSize 18
            , tiAnchor anStart
            , tiSubtitle "Each axis runs from the lowest (centre) to the highest (outer ring) value among all listings of that model"
            , tiSubtitleFontSize 13
            ]
        , width 640
        , height (640)
        , cfg []
        , projection [ prType azimuthalEquidistant, prRotate 0 90 180, prScale 330 ]
        , layer [ axesSpec, lineSpec, pointSpec, labelSpec ]
        ]
```


_Key takeaways or insights from visualisation 3 here._

_Final wrap up here._

{(references|}

{|references)}
