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

#

#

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


Using data from the [Department for Transport (2025)](#references), it seems that people are indeed taking less trips than they did a decade or two ago, before the pandemic occured. We can see that the older group of the younger demographic are also affected, but we can see it is less than the younger of this demographic shown. This could indicate that the newer people joining the age group are not travelling as much as the older people from the early 2000s, when they were of the same age. If we look between 2002 and 2006, there does seem to be a decent amount of travelling, and after this range, we see decreasing trends across all modes of transport.


So we know young people are not travelling as often. Can we really pin this wholly on the economy though?

#

#

## Well, why are we seeing reduced car usage?

Driving is one of the most common forms of travel within one's own country. In Europe, you can even freely drive between a dozen or so countries. So why are we seeing the push away from cars and the pull towards public transport and other alternate travel types?

Well, for starters fuel prices have been on an upwards trend, using figures from the ([Department for Energy Security and Net Zero (2026)](#references)). For current drivers who already have a car, it doesn't look great, but they've already bought into the system and will have to live with it. For people looking to buy into the car market, they would be driven away by this.

A key thing we need to now keep in mind is making sure if we choose a car, we have to make sure the MPG is somewhat acceptable. A decent MPG would be greater than 30 MPG, so we can avoid having to fill our car up as frequently as a lower-MPG car. ([Ageas (2024)](#references), [Vertu Motors (2026)](#references))

This trend is predicted to hold for the near-future. Government policy points towards this, with duty prices rising with inflation after June 30th, 2027 ([UK Government (2026)](#references)). We can see this below. Without cheaper fuel prices, a car ends up being a massive budget sink, and disproportionately affects those who are worse off financially.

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

Couple the above pricing for fuel with average car prices on the second-hand market and we have a situation where it's a surprise any young people drive:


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

Unfortunately, rising prices are reflected by all manufacturers and models for their newer models. Prices are increasing by more and more every year, we don't see a linear trend with car model years. The more time goes by, the higher and higher car prices climb. Year after year, higher and higher entry prices, climbing to levels that newer drivers may not be able to afford at a younger age. Instead of a nice, linear buy-in, which would indicate stable pricing, we see a something akin to an exponential increase - a rapid upshot in prices.

Can we still beat the curve? Is there any hope left for new drivers? Could we find something that enables cheap car travel?

#

#


## If I were a young person buying looking for a cheap, first car, who do I purchase from?

Not all manufacturers must offer the same price, even if prices increase further and further. Even if future cars keep getting more expensive, the plus side is that older cars should still stay relatively unaffected by price hikes on newer cars. ([Autotrader (2026)](#references))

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

#

#

## Are there any manufacturing years we should avoid from Vauxhall?


Having the cheapest pricings for a wide range of models is great, but, it isn't the full picture. We can't assume Vauxhall is the best beacause they are the cheapest. Most of the time, cheaper isn't always better. We could be trading lower upfront costs for future long-term burden (long-term costs in maintenance and part replacement).

Mileage can sometimes be a good gauge of usage from previous owner - how much wear and tear a car has gone through before it comes into your hands. It is just one metric, though. But, it's one of the easiest and first steps a new driver can take into finding a good car for themselves. ([Auto Express, n.d.](#references))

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
                    ,pAxis [ axTitle "Mean\nPrice\n(£)", axTitleAngle 0, axTitlePadding -37 ]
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

We see a mileage peak in the lower years, at 2004. Higher mileages may mean maintenance issues can occur. It could also mean that the cars which were treated poorly were scrapped due to repair costs, so we could be seeing cars that have been taken care of by their owners.

So, we have to avoid 2004 and everything around that general year so give or take 10 years (2014 has an average mileage below 50k).

We have our eyes on the manufacturer, and the model years to look for for their range. We still have to revisit our problem of fuel, though.



#

#

## How well do Vauxhalls do on fuel economy?

Fuel economy will indicate how often we can refuel on a low budget. We've narrowed down what years we might be looking for, the mileages we could hope to see and prices. The final step is finding out which models have the best fuel economy for all Vauxhalls and then choosing a few cars from there, with tradeoffs for specific aspects mentioned before:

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


Vauxhalls overall seem to have good fuel economy for both Diesel and Petrol, but it seems that with current fuel prices being so high, Diesel would be the better offering. This is especially true, given the MPGs nearly reaching over 80 MPG for these aggregated values.

We should now finalise a few listings, just to show how tradeoffs would look in the real-world. Let's pick a few Vauxhalls we could purchase, and show their statistics for comparison. This will help see how we might have to sacrifice some things, compared to the aggregated averages shown, which might smooth out the downsides, when choosing a singular listing that is by itself: 


```elm {v interactive}
modelRadar : Spec
modelRadar =
    let
        modelNames =
            [ "Astra", "Corsa", "Insignia", "Mokka X" ]

        modelColours =
            [ "#ffc853", "#6bc9ff", "#7effdd", "#ff79c3"  ]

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
                << normaliseFixed "price" 4500 11000
                << normalise "mileage"
                << normaliseFixed "mileage" -10000 70000
                << normalise "mpg"
                << normaliseFixed "mpg" 40 84
                << normalise "year"
                << normaliseFixed "year" 2014 2017
                << normalise "engineSize"
                << normaliseFixed "engineSize" 1 2
                << normalise "tax"
                << normaliseFixed "tax" 0 145
                << calculateAs "datum.fuelType == 'Diesel' ? 1 : 0.5" "n_diesel"
                
                << calculateAs "datum.modelName == 'Insignia' ? 1 - datum.n_mileage : datum.n_mileage" "score"
                << filter (fiExpr "(datum.modelName != 'Corsa' || (datum.year == 2016 && datum.price == 6100 && datum.mileage == 15000)) && (datum.modelName != 'Astra' || (datum.year == 2016 && datum.price == 7999 && datum.mileage == 26719))")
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
                , point [ maFilled True, maSize 240, maOpacity 1 ]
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
        [ title "Best Picks Across the Vauxhall Range" [ tiFontSize 22]
        , width 666
        , height 666
        , cfg []
        , projection [ prType azimuthalEquidistant, prRotate 0 90 180, prScale 500 ]
        , layer [ axesSpec, lineSpec, pointSpec, labelSpec ]
        ]
```

We have 4 models, each excelling in their own area on the radial chart. By hovering over, you can see the specific values for each of the cars.

#

### Our Final Contenders

#### Astra

![](images/astra.webp)

First up for our selection is the Astra, in Orange. It has the best MPG, thanks to being a Diesel make, at 83.1 MPG. It has quite low mileage for its year (2016), as seen in *Vauxhall Fuel Economy Across Models - Diesel and Petrol*. No road tax and the second-highest engine size. The only thing is that its a slightly older model, but that becomes a non-issue when we see the mileage for it. As a basic hatchback, it has decent versatility.

#### Corsa
![](images/corsa.webp)

Next up is the Corsa, represented by Blue. It is only one year out from the 2014 mark where we deem the average mileage to be a bit high. In most aspects, it seems to be a worse Astra; worse MPG, worse engine size - which means hill climbs will be a bit more difficult - and higher road tax.
It does use Petrol, so if the prices for fuel are significantly different between Petrol and Diesel, it makes sense to go for the Corsa. It does have more than 10k miles knocked off compared to the Astra, and the lowest price - half off, comapred to the Astra.

Basically, it's a worse Astra but it has lower mileage and price. If you're needing to spend a bit less, it's still a great car that will get the job done well.

#### Insignia
![](images/insignia.webp)

Our Turquoise for the Insignia seems even worse than the Corsa, but if we take into consideration it has the lowest mileage - at only a thousand miles, and the largest engine then it certainly stands out there. Having a mileage of only a thousand means it's practically brand-new and for around £11k and a breakout from the hatchback design into a saloon car, it shows how specific needs may steer final purchases in different directions, while still being in the relatively affordable category (comparing to the average price for 2015 cars as a whole its around £650 cheaper than the average, which while only being around 5.5% cheaper than the average, it's mileage is 98% lower than the average for 2015 Vauxhalls). 

#### Mokka
![](images/mokka.jpg)

While the Mokka, in Magenta, looks bad on paper, you have to take into account the increased space inside and storage capacity. Its mileage is quite bad when comapred to the average of 25k miles for 2017 Vauxhalls (and when seeing our original 2014-based 50k cutoff). Having the worst MPG of the group, it tries to make up for it in size and model year, being the newest of the group.

If you need space for hauling luggages to the airport, or a large people-mover, this would be the one to go for.


## Conclusions and Comments

While it is possible to get a car, depending on what you need (storage, mileage, pricing, MPG, low Road Tax, etc.), it looks like it will keep getting more and more difficult as time goes on, as we lose more older listings and gain newer, more expensive listings.

Vauxhall is the best starting point for a newer buyers, who will be prioritsing lower upfront costs. They have, on average, the lowest pricing and mileage. However, this isn't to say they're the one and only option to choose from. There are many other value models available from comparable manufacturers like Skoda, Hyundi and Ford, even if these specific models for Vauxhall were not available at a later date. They might offer other features we've overlooked for the sake of prioritising affordability. Some cars may not come with native support for Android Auto or Apple Carplay. They might have different interior designs that may or may not suit specific use-cases for each individual buyer. What's good for one person may not be useful for another, but choosing a Vauxhall is a decent choice for buyers looking to get the most out of every penny spent.

As these comments and analyses apply to the UK and its demographics, the name Vauxhall has been used. For non-UK models, the manufacturer name is Opel.

{(references|}

**Auto Express** (n.d.) [Don't shy away from high mileage used cars](https://autoexpress.co.uk/buying-car/364714/dont-shy-away-high-mileage-used-cars). _Auto Express_

**Autotrader** (2026) [Used car market gains momentum as both independent & franchise retailers record growth for first time this year](https://plc.autotrader.co.uk/news-views/press-releases/used-car-market-gains-momentum-as-both-independent-franchise-retailers-record-growth-for-first-time-this-year/). _Autotrader Group plc_, 8 September

**Autotrader** (2026) [Autotrader reveal used car price stable as forecourts fire up in fast-paced February](https://plc.autotrader.co.uk/news-views/press-releases/autotrader-reveal-used-car-price-stable-as-forecourts-fire-up-in-fast-paced-february/). _Autotrader Group plc_, 16 March

**Ageas** (2024) [Petrol vs diesel: how to maximise your fuel efficiency](https://www.ageas.co.uk/solved/your-car/petrol-vs-diesel-how-to-maximize-your-fuel-efficiency). _Ageas Insurance_

**Department for Energy Security and Net Zero** (2026) [Weekly road fuel prices](https://www.gov.uk/government/statistics/weekly-road-fuel-prices). _GOV.UK_

**Department for Transport** (2025) [National Travel Survey: 2024](https://www.gov.uk/government/statistics/national-travel-survey-2024). _GOV.UK_

**Department for Transport** (2026) [NTS 2025: Household car availability and trends in car trips](https://www.gov.uk/government/statistics/national-travel-survey-2025/nts-2025-household-car-availability-and-trends-in-car-trips). _GOV.UK_

**UK Government** (2026) [Extension to the cut in Fuel Duty rates to July 2027](https://www.gov.uk/government/publications/fuel-duty-extension-to-the-cut-in-rates-to-july-2027/extension-to-the-cut-in-fuel-duty-rates-to-july-2027). _GOV.UK_

**Vertu Motors** (2024) [What is a good MPG? Average car MPG explained](https://www.vertumotors.com/news/what-is-a-good-mpg-average-car-mpg-explained/). _Vertu Motors PLC_

**Brewer, C., Hatchard, G. and Harrower, M.** (2003) [ColorBrewer in print: A catalog of color schemes for maps.](http://tinyurl.com/yb6zcldg) _Cartography and Geographic Information Science_, 30(1), pp.5-32

**Byron, L. and Wattenberg, M.** (2008) [Stacked graphs – geometry and aesthetics.](http://leebyron.com/streamgraph/stackedgraphs_byron_wattenberg.pdf) _IEEE Transactions on Visualization and Computer Graphics_, 14(6), pp.1245-1252.

**Gleicher, M., Albers, D., Walker, R., Jusufi, I., Hansen, C. and Roberts, J.** (2011) [Visual comparison for information visualization](https://go.exlibris.link/GRVzHyPn). _Information Visualization_ 10(4), pp.289-309.

**Mackinlay, J.** (1986) [Automating the design of graphical presentations of relational information](https://dl.acm.org/doi/10.1145/22949.22950), _ACM Transactions on Graphics_, 5(2) pp.110-141

**Munzner, T.** (2015) Chapter 5: _Marks and Channels_, pp.94-115 in [Visualization Analysis and Design](https://go.exlibris.link/9jMy6fQG), CRC Press

**Satyanarayan, A., Moritz, D., Wongsuphasawat, K. and Heer, J.** (2017) [Vega-Lite: A Grammar of Interactive Graphics](https://files.osf.io/v1/resources/mqzyx/providers/osfstorage/5be5e643d354e900197998bd?action=download&version=1&direct&format=pdf). _IEEE Transactions on Visualization and Computer Graphics_, 23(1), pp.341-350.

**Shneiderman, B.** (1996) [The eyes have it: A task by data type taxonomy for information visualization](https://drum.lib.umd.edu/bitstream/handle/1903/5784/TR_96-66.pdf), _Proceedings of the IEEE Symposium on Visual Languages_, pp.336-343.

**Tufte, E.** (2001) [The Visual Display of Quantitative Information](https://go.exlibris.link/HRpwwyBl), Graphics Press.

**Ware, C.** (2021) [Information Visualization: Perception for Design](https://go.exlibris.link/MqVhLW9Y), London: Morgan-Kaufmann

**Wood, J., Kachkaev, A. and Dykes, J.** (2019) [Design exposition with literate visualization](https://openaccess.city.ac.uk/20081). _IEEE Transactions on Visualization and Computer Graphics_, 25(1) pp.759-768.

{|references)}
