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


## Are younger people using cars as much as they used to?

We hear anecodtally that people are travelling less, by cars or other modes of transports.

Now, a car doesn't seem like a necessity for some, but it is for others. In the trades, having a van is required, as well as a license. It enables easy storage and transport of tools, in the back of the van. That wouldn't be possible on public transport, for obvious reasons.

Buses also have predetermined routes they must take so they can't drop you off at a work site or customer's house.

So driving is important in a lot of people's lives.

For people who don't drive for their work, it's still very important. There is no need to rush or worry about missing a bus; you can leave on your own time. For young people that means less time standing in the cold, waiting for a bus that could get cancelled or delayed and more time actually spent hanging out with friends.

Is this flexible mode of transport popular among younger people? Let's see how these demographics has been travelling over time, up to recent years:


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

#

## Well, why are we seeing reduced car usage?

Driving is one of the most common forms of travel within one's own country. In Europe, you can even freely drive between a dozen or so countries. So why are we seeing the push away from cars and the pull towards public transport and other alternate travel types?

Well, for starters fuel prices have been on an upwards trend. For current drivers who already have a car, it doesn't look great, but they've already bought into the system. People looking to buy into the car market would be driven away by this.

This trend is predicted to hold for the near-future (cite). We can see this below. Without cheaper fuel prices, a car ends up being a massive budget sink, and disproportionately affects those who are worse off financially.

If you can't afford the fuel, you're left with just a metal box.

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

        cfg =
            configure
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])
                << configuration (coAxis [axcoLabelFontSize 16, axcoTitleFontSize 16])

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
                    , pAxis [ axTitle "Pump\nprice\n(pence per\nlitre)", axTitleAngle 0, axTitlePadding 0]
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
        [title "Fuel Prices Over Time - 2003 to 2026" [ tiFontSize 22]
        , width 640
        , height (640/1.618)
        , fuelData
        , trans []
        , enc []
        , cfg []
        , line [ maStrokeWidth 2 ]
        ]
```

Couple this with average car prices on the second-hand market and we have a situation where it's a surprise any young people drive:


```elm {v interactive}
priceAllMakes2 : Spec
priceAllMakes2 =
    let
        carData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/car_listings_cleaned.csv"
                [ parse [ ( "year",foNum ),( "price",foNum ), ("mileage",foNum) ] ]

        trans =
            transform
                << aggregate
                    [ opAs opMean "price" "meanPrice"
                    , opAs opMean "mileage" "meanMileage"
                    , opAs opCount "" "listings"
                    ]
                    [ "year" ]
                << filter (fiExpr "datum.listings >= 9")

        cfg =
            configure
                << configuration (coAxis [ axcoLabelFontSize 16, axcoTitleFontSize 16 ])
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])

        enc =
            encoding
                << position X
                    [ pName "year"
                    , pQuant
                    , pAxis [ axTitle "Vehicle model year", axFormat "d" ]
                    ]
                << position Y
                    [ pName "meanPrice"
                    , pQuant
                    , pAxis [ axTitle "Mean\nPrice (£)", axTitleAngle 0, axTitlePadding 15 ]
                    ]
                << order [ oName "year", oQuant ]

        lineLayer =
            asSpec [ line [ maStrokeWidth 2, maInterpolate miMonotone, maColor "#888888" ] ]

        pointLayer =
            asSpec
                [ (encoding
                    << color
                        [ mName "meanPrice"
                        , mQuant
                        , mTitle "Mean price (£)"
                        , mScale [ scType scLog, scScheme "teals" [] ]
                        , mLegend
                        [ leOrient loBottom
                        , leDirection moHorizontal
                        , leGradientLength 560
                        , leGradientThickness 20
                        , leFormat ",.0f"
                        , leValues (nums [ 3000, 5000, 10000, 20000, 30000 ])
                        ]
                        ]
                    << tooltips
                        [ [ tName "year", tQuant ]
                        , [ tName "meanPrice", tQuant, tFormat ",.0f" ]
                        , [ tName "meanMileage", tQuant, tFormat ",.0f" ]
                        , [ tName "listings", tQuant ]
                        ]
                  )
                    []
                , point [ maFilled True, maSize 200, maOpacity 1 ]
                ]
    in
    toVegaLite
        [ title "Average Pricing for All Car Listings"
        [ tiFontSize 22] 
        , width 640
        , height (640/1.618)
        , carData
        , trans []
        , enc []
        , cfg []
        , layer [ lineLayer, pointLayer ]
        ]
```

Unfortunately, rising prices are reflected by all manufacturers and models. Prices are increasing by more and more every year, we don't see a linear trend with car model years. The more time goes by, the higher and higher car prices climb. Year after year, higher and higher entry prices, climbing to levels that newer drivers may not be able to afford at a younger age. Instead of a nice, linear buy-in, which would indicate stable pricing, we see a more exponential increase - a rapid upshot in prices.

Can we still beat the curve? Is there any hope left for new drivers? Could we find something that enables cheap car travel?

#

#


## If I were a young person buying looking for a cheap, first car, who do I purchase from?

Not all manufacturers must offer the same price, even if prices increase further and further. Even if future cars keep getting more expensive, the plus side is that older cars should still stay relatively unaffected by these price hikes.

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
                    , pAxis [ axTitle ""  ]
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
        [ title "Pricing Across Different Manufacturers" [ tiFontSize 22],width 640,height (640/1.618),carData,trans [],enc [], cfg[] ,rect [] ]
```

Vauxhall seems to have the one of the lowest pricings for a wide range of years. They're beaten by Hyundi for a year (2007, darker colouring) and Skoda for only two years (2009 and 2010, again, a darker colour than Vauxhall), from 2000 to 2020.


## Are there any manufacturing years we should avoid from Vauxhall?


Having the cheapest pricings for a wide range of models is great, but, it isn't the full picture. We can't assume Vauxhall is the best beacause they are the cheapest. Most of the time, cheaper isn't always better. We could be trading lower upfront costs for future long-term burden (long-term costs in maintenance and part replacement).

Mileage can sometimes be a good gauge of usage from previous owner - how much wear and tear a car has gone through before it comes into your hands. (cite)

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
        [ title "Price Scaling with Mileage"
        [ tiFontSize 22], width 640,height (640/1.618),carData,trans [],enc [], cfg[] ,line [ maStrokeWidth 2,maInterpolate miMonotone,maPoint (pmMarker [ maSize 20 ])] ]
```

Vauxhall not only have the cheapest prices, but they also have the lowest mileages for a given price range. This could indicate better longevity, as cars usually require more work to be done as they age, from standard wear and tear (parts like the drive belt wearing out), to previous accidents or other damage that can permanently affect its performance over the coming years.

Let's also see which years have highest peaks for mileage, across the Vauxhall range and what model years are most common online, on second-hand markets:


```elm {v}
mileageVauxhallCombined : Spec
mileageVauxhallCombined =
    let
        carData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/car_listings_cleaned.csv"
                [ parse [ ( "year", foNum ), ( "mileage", foNum ) ] ]

        cfg =
            configure
                << configuration (coAxis [ axcoLabelFontSize 16, axcoTitleFontSize 16 ])
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])

        transBars =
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

        encBars =
            encoding
                << position X
                    [ pName "year"
                    , pOrdinal
                    , pAxis [ axTitle "Vehicle model year", axLabelAngle 45, axFormat "d" ]
                    ]
                << position Y
                    [ pName "meanMileage"
                    , pQuant
                    , pScale [ scZero True ]
                    , pAxis [ axTitle "Mean\nmileage,\nall\nVauxhall\nmakes\n(bars, miles)", axGrid False, axTitleAngle 0, axTitlePadding -82 ]
                    ]
                << color
                    [ mName "highlight"
                    , mNominal
                    , mScale
                        [ scDomain (doStrs [ "Highest", "Other" ])
                        , scRange (raStrs [ "#cf4343", "#7499c4" ])
                        ]
                    , mLegend []
                    ]

        barLayer =
            asSpec [ carData, transBars [], encBars [], bar [] ]

        transLine =
            transform
                << filter (fiExpr "datum.manufacturer == 'vauxhall' && isValid(datum.year) && datum.year >= 2000")
                << aggregate
                    [ opAs opCount "" "vauxhallListings" ]
                    [ "year" ]

        encLine =
            encoding
                << position X
                    [ pName "year"
                    , pOrdinal
                    ]
                << position Y
                    [ pName "vauxhallListings"
                    , pQuant
                    , pScale [ scZero True ]
                    , pAxis [ axTitle "Vauxhall\nlistings (line)", axOrient siRight, axGrid False, axTitleAngle 0]
                    ]

        lineLayer =
            asSpec
                [ carData
                , transLine []
                , encLine []
                , line [ maStrokeWidth 3, maColor "#222222", maPoint (pmMarker [ maSize 60 ]) ]
                ]

        res =
            resolve
                << resolution (reScale [ ( chY, reIndependent ) ])
    in
    toVegaLite
        [  title "Vauxhall Mileage Peaks - Vauxhall Listings Peaks" [ tiFontSize 22],
        width 640
        , height (640 / 1.618)
        , cfg []
        , res []
        , layer [ barLayer, lineLayer ]
        ]
```

We see that the older the car is, the more likely we are to see higher mileages. This is expected; the longer you own a car, the more likely you are to use it. Higher mileages may mean maintenance issues can occur. It could also mean that the cars which were treated poorly were scrapped due to repair costs, so we could be seeing cars that have been taken care of by their owners.

So, we have to avoid 2004 and everything around that general year so give or take 10 years (2014 has an average mileage below 50k).

We have our eyes on the manufacturer, and the model years to look for for their range. We still have to revisit our problem of fuel, though.



#

#

## What are day-to-day running costs like for a car?

Fuel economy dictates how often we can use our first car, so let's see which model has the best fuel economy for all Vauxhalls:

```elm {v interactive}
vauxhallMpg : Spec
vauxhallMpg =
    let
        carData =
            dataFromUrl "https://raw.githubusercontent.com/YusufA739/DV/refs/heads/master/datavis/in3030Datavis-main/portfolio/project/car_listings_cleaned.csv"
                [ parse [ ( "year", foNum ), ( "price", foNum ), ( "tax", foNum ), ( "mpg", foNum ) ] ]

        trans =
            transform
                << filter (fiExpr "datum.manufacturer == 'vauxhall' && isValid(datum.mpg) ")
                << calculateAs "trim(datum.model) + ' (' + datum.fuelType + ')'" "modelFuel"
                << aggregate
                    [ opAs opMean "mpg" "meanMpg"
                    , opAs opMean "price" "meanPrice"
                    , opAs opMean "tax" "meanTax"
                    , opAs opCount "" "listings"
                    ]
                    [ "modelFuel", "fuelType" ]
                << filter (fiExpr "datum.listings >= 30")

        cfg =
            configure
                << configuration (coAxis [ axcoLabelFontSize 16, axcoTitleFontSize 16 ])
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])

        enc =
            encoding
                << position X
                    [ pName "meanMpg"
                    , pQuant
                    , pAxis [ axTitle "Mean fuel economy (miles per gallon)" ]
                    ]
                << position Y
                    [ pName "modelFuel"
                    , pNominal
                    , pSort [ soByField "meanMpg" opMean, soDescending ]
                    , pAxis [ axTitle "" ]
                    ]
                << color
                    [ mName "fuelType"
                    , mNominal
                    , mTitle "Fuel type"
                    , mLegend [ leOrient loBottom, leDirection moHorizontal ]
                    ]
                << tooltips
                    [ [ tName "modelFuel", tNominal ]
                    , [ tName "meanMpg", tQuant, tFormat ".1f" ]
                    , [ tName "meanPrice", tQuant, tFormat ",.0f" ]
                    , [ tName "meanTax", tQuant, tFormat ",.0f" ]
                    , [ tName "listings", tQuant ]
                    ]
    in
    toVegaLite
        [ title "Vauxhall Fuel Economy Across Models - Diesel and Petrol" [ tiFontSize 22],
        width 640
        , height 500
        , carData
        , trans []
        , enc []
        , cfg []
        , bar []
        ]
```


Vauxhalls overall have good fuel economy, good price and have a variety for different fuel types, so we have flexibility for whichever fuel price we choose.

Finally, lets pick a few Vauxhalls we could purchase, and show their statistics for comparison: 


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

        axisKeys =
            [ "n_price", "n_mileage", "n_mpg", "n_year", "n_engineSize", "n_tax", "n_diesel", "n_priceClose" ]

        axisNames =
            [ "Price", "Mileage", "MPG", "Model year", "Engine size", "Road tax", "Diesel (1) / Petrol (0.5)", "Price" ]

        asArray items =
            "['" ++ String.join "','" items ++ "']"

        angleStep =
            360 / 7

        rangeOps =
            List.concatMap
                (\f -> [ opAs opMin f ("min_" ++ f), opAs opMax f ("max_" ++ f) ])
                [ "price", "mileage", "mpg", "year", "engineSize", "tax" ]

        normaliseFixed var lower upper =
            calculateAs
                ("max(0, min(1, (datum." ++ var ++ " - " ++ String.fromFloat lower ++ ") / " ++ String.fromFloat (upper - lower) ++ "))")
                ("n_" ++ var)

        normalise f =
            calculateAs
                ("(datum.max_" ++ f ++ " == datum.min_" ++ f ++ ") ? 0.5 : (datum." ++ f ++ " - datum.min_" ++ f ++ ") / (datum.max_" ++ f ++ " - datum.min_" ++ f ++ ")")
                ("n_" ++ f)

        trans =
            transform
                << calculateAs "trim(datum.model)" "modelName"
                << filter (fiExpr ("datum.manufacturer == 'vauxhall' && indexof(" ++ asArray modelNames ++ ", datum.modelName) >= 0 && datum.engineSize > 0 && datum.mpg > 0 && isValid(datum.price) && isValid(datum.mileage)"))
                
                << filter (fiExpr "datum.year > 2014")
                << joinAggregate [ opAs opMedian "price" "medPrice" ] [ wiGroupBy [ "modelName" ] ]
                << filter (fiExpr "datum.price <= datum.medPrice")
                
                << joinAggregate rangeOps [ wiGroupBy [ "modelName" ] ]
                << normalise "price"
                << normaliseFixed "price" 4500 7000
                << normalise "mileage"
                << normaliseFixed "mileage" 0 130000
                << normalise "mpg"
                << normaliseFixed "mpg" 40 84
                << normalise "year"
                << normaliseFixed "year" 2014 2017
                << normalise "engineSize"
                << normalise "tax"
                << normaliseFixed "tax" 0 150
                << calculateAs "datum.fuelType == 'Diesel' ? 1 : 0.5" "n_diesel"
                
                << calculateAs "datum.modelName == 'Insignia' ? 1 - datum.n_mileage : datum.n_mileage" "score"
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
                << opacity [ mCondition (prParam "hoverLine") [ mNum 1 ] [ mNum 0.15 ] ]
                << opacity [ mCondition (prParam "hoverPoint") [ mNum 1 ] [ mNum 0.15 ] ]

        axesSpec =
            asSpec
                [ graticule [ grStep ( angleStep, 7.5 ), grExtent ( -180, -59.999 ) ( 180, -90 ) ]
                , geoshape [ maColor "black", maFilled False, maStrokeWidth 0.3 ]
                ]

        lineSpec =
            asSpec [ carData, trans []
                , (params << param "hoverLine" [ paSelect sePoint [ seOn "mouseover", seFields [ "modelName" ], seClear "mouseout" ] ]) [], posEnc [], line [ maStrokeWidth 4] ]

        pointSpec =
            asSpec
                [ carData
                , trans []
                , (params << param "hoverPoint" [ paSelect sePoint [ seOn "mouseover", seFields [ "modelName" ], seClear "mouseout" ] ]) []
                , (posEnc
                    << tooltips
                        [ [ tName "modelName", tNominal, tTitle "Model" ]
                        , [ tName "axisLabel", tNominal, tTitle "Axis" ]
                        , [ tName "value", tQuant, tTitle "Relative to candidates (0 to 1)", tFormat ".2f" ]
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
                , point [ maFilled True, maSize 120, maOpacity 1 ]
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
                << configuration (coLegend [ lecoLabelFontSize 16, lecoTitleFontSize 16 ])
    in
    toVegaLite
        [ title "Best Picks From Each Vauxhall Model" [ tiFontSize 22]
        , width 666
        , height 666
        , cfg []
        , projection [ prType azimuthalEquidistant, prRotate 0 90 180, prScale 500 ]
        , layer [ axesSpec, lineSpec, pointSpec, labelSpec ]
        ]
```

We have 4 models, each excelling in their own area on the radial chart. By hovering over, you can see the specific values for each of

While it is possible to get a car, depending on what you need (space, mileage, pricing, MPG, low Road Tax, etc.), it looks like it will keep getting more and more difficult as time goes on, as we lose more older listings and gain newer, more expensive listings.

Vauxhall is unbeaten on pricing and mileage, however there are many other listings available for comparable manufacturers like Skoda,  Hyundi and Ford, even if these specific models for Vauxhall were all sold.

{(references|}

{|references)}
