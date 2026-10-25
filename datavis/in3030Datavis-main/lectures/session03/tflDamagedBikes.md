---
id: litvis

follows: tflBikeData
---

@import "../css/datavis.less"

## Mapping Damaged Bikes

A simple map that symbolises each station's damaged bikes at its London location.

_Hover pointer over a symbol to show its station name._

```elm {l v interactive}
sampleMap : Spec
sampleMap =
    let
        data =
            dataFromColumns []
                << dataColumn "station" (strColumn "commonName" combinedTable |> strs)
                << dataColumn "longitude" (numColumn "lon" combinedTable |> nums)
                << dataColumn "latitude" (numColumn "lat" combinedTable |> nums)
                << dataColumn "damaged" (numColumn "NbDamaged" combinedTable |> nums)

        enc =
            encoding
                << position Longitude [ pName "longitude" ]
                << position Latitude [ pName "latitude" ]
                << size [ mName "damaged", mQuant ]
                << color [ mName "damaged", mQuant, mScale [ scScheme "reds" [] ] ]
                << tooltip [ tName "station" ]
    in
    toVegaLite [ width 600, height 400, data [], enc [], circle [] ]
```
