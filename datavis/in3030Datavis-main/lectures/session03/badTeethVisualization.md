---
id: litvis

follows: badTeethData
---

@import "../css/datavis.less"

# Mapping Global Data

The question we wish to ask of the data is, _to what extent does the global pattern of dental health reflect the general patterns of health and economic development in 2004? What are the patterns of difference and similarity?_ For the moment, we will take 'general patterns of health and economic development' to be a general knowledge of global development rather than a separate dataset.

To confirm we can process the data, let's first create a simple frequency histogram of the bad teeth table:

```elm {l v}
histogram : Spec
histogram =
    let
        data =
            dataFromColumns []
                << dataColumn "badTeeth" (numColumn "badTeethPerChild" badTeethTable |> nums)

        enc =
            encoding
                << position X [ pName "badTeeth", pQuant, pBin [] ]
                << position Y [ pQuant, pAggregate opCount ]
    in
    toVegaLite [ data [], enc [], bar [] ]
```

We can provide a simple map of the data by plotting circles sized in proportion to the number of bad teeth per child at their geographic locations:

```elm {l v}
circleMap : Spec
circleMap =
    let
        data =
            dataFromColumns []
                << dataColumn "lon" (numColumn "longitude" badTeethGeoTable |> nums)
                << dataColumn "lat" (numColumn "latitude" badTeethGeoTable |> nums)
                << dataColumn "badTeeth" (numColumn "badTeethPerChild" badTeethGeoTable |> nums)
                << dataColumn "continent" (strColumn "Continent" badTeethGeoTable |> strs)

        enc =
            encoding
                << position Longitude [ pName "lon", pQuant ]
                << position Latitude [ pName "lat", pQuant ]
                << size [ mName "badTeeth", mQuant ]
                << color [ mName "continent" ]
    in
    toVegaLite [ width 700, height 300, data [], circle [], enc [] ]
```

You may be able to see the implied continental outlines from the circles, but we could make things easier to interpret if we combined with a bit more geographic context.

_We will consider how to do this in Session 8 on geographic layout._
