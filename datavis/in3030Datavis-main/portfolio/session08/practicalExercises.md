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

# Session 8: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

{|task)}

## 1. Labelling spatial features


```elm {l=hidden}
carOwnershipTable : Table
carOwnershipTable =
    """borough, carOwnership
       Barking and Dagenham,60.4
       Barnet,71.3
       Bexley,76.3
       Brent,57.0
       Bromley,76.5
       Camden,38.9
       City of London,30.6
       Croydon,66.5
       Ealing,64.7
       Enfield,67.5
       Greenwich,58.0
       Hackney, 35.4
       Hammersmith and Fulham,44.8
       Haringey,48.2
       Harrow,76.5
       Havering,77.0
       Hillingdon,77.3
       Hounslow,68.4
       Islington,35.3
       Kensington and Chelsea,44.0
       Kingston upon Thames,74.9
       Lambeth,42.2
       Lewisham,51.9
       Merton,67.4
       Newham,47.9
       Redbridge,72.1
       Richmond upon Thames,75.3
       Southwark,41.6
       Sutton,76.6
       Tower Hamlets,37.0
       Waltham Forest,58.1
       Wandsworth,54.7
       Westminster,37.1"""
        |> fromCSV
```

```elm {l}
londonLabels : Spec
londonLabels =
    let
        centroidData =
            dataFromUrl "https://gicentre.github.io/data/geoTutorials/londonCentroids.csv"

        enc =
            encoding
                << position Longitude [ pName "cx" ]
                << position Latitude [ pName "cy" ]
                << text [ tName "FID", tNominal ]
    in
    asSpec [ centroidData [], enc [], textMark [ maDy 4, maFontSize 9, maColor "#222" ] ]
```

```elm {l v interactive highlight=[13-14,19-21,37]}
londonCircles : Spec
londonCircles =
    let
        geoData =
            dataFromUrl "https://gicentre.github.io/data/geoTutorials/londonBoroughs.json"
                [ topojsonFeature "boroughs" ]

        carData =
            dataFromColumns []
                << dataColumn "borough" (strColumn "borough" carOwnershipTable |> strs)
                << dataColumn "carOwnership" (numColumn "carOwnership" carOwnershipTable |> nums)

        centroidData =
            dataFromUrl "https://gicentre.github.io/data/geoTutorials/londonCentroids.csv"

        backgroundSpec =
            asSpec [ geoData, geoshape [ maFill "#ddd", maStroke "white" ] ]

        trans =
            transform
                << lookup "FID" (carData []) "borough" (luFields [ "carOwnership" ])

        enc =
            encoding
                << position Longitude [ pName "cx" ]
                << position Latitude [ pName "cy" ]
                << size
                    [ mName "carOwnership"
                    , mScale [ scRange (raNums [ 0, 1000 ]), scType scPow, scExponent (1 / 0.86) ]
                    ]
                << tooltips
                    [ [ tName "FID" ]
                    , [ tName "carOwnership" ]
                    ]

        circleSpec =
            asSpec [ centroidData [], trans [], enc [], circle [ maOpacity 0.5 ] ]

        cfg =
            configure
                << configuration (coView [ vicoStroke Nothing ])
                << configuration (coLegend [ lecoOrient loBottomRight, lecoOffset 0 ])
    in
    toVegaLite
        [ width 640, height 480, cfg [], layer [ backgroundSpec, circleSpec, londonLabels ] ]
```



## 2. Map Projections

| Task | Projection and rotation | Justification |
| --- | --- | --- |
| Global distribution of bad teeth per capita | Equal Earth, rotation `0, 0, 0` | As values are spread across the earth, making it equal earth projection allows us to see densities of bad teeth values easier for a given area or country. This prevents Africa having denser values than more polar located countries (higher latitudes). The map is still recognisable for non-informed people, on the issues of map projections |
| Arctic ice sheet fluctuation over the last 50 years | azimuthal equal-area  `0, -90, 0` | As the artic is the key focus, it makes sense to centre on that. Equal area to make analysis of different time periods of ice sheet easier and more informative. |
| Inter-country migration flows | Mercator `0, 0, 0` | Easier to follow curved lines on a flat map, instead of on a map that has curved latitudes or longitudes or both.|
| Bird migration patterns from the Netherlands to Europe, Asia and Africa | Azimuthal equidistant, centred on the Netherlands`-5, -52, 0` | The image looks almost 3d looking. This would be very useful to see the migration patterns as all the land that is of focus is in frame |
| Crime patterns in the West Midlands | Mercator | There isnt enough distortion from a mercator map to affect such a small area. It would look like a normal map that everyone is used to seeing|
| Global incidences of Coronavirus | Equal Earth, rotation `0, 0, 0` | Easier comparison to see case density in countries and to see how spread out in a certain country cases were. This could then show how some ports or hubs for travel have higher cases but inland locations do not.  |
| Major ocean current flows | Equirectangular, rotation `0, 0, 0` | Should have equal sizing but show curved lines on a grid of fixed, straight lines |


## 3. Global data geospatial challenge


```elm {v hidden}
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
                << size [ mName "badTeeth", mQuant, mScale [scType scLinear, scRange (raNums [-10, 250])] ]
                << color [ mName "continent" ]
    in
    toVegaLite [ width 0, height 0, data [], circle [maSize 10], enc [] ]
```

```elm {v}
globalMap : Spec
globalMap =
    let
        countryBoundaries =
            dataFromUrl "https://cdn.jsdelivr.net/npm/visionscarto-world-atlas/world/110m.json"
                [ topojsonFeature "countries" ]

        countryNames =
            dataFromUrl "https://cdn.jsdelivr.net/npm/vega-datasets@2/data/world-110m-country-names.tsv" []

        joinData =
            transform
                << lookup "id" countryNames "id" (luAs "country")
                

        boundaryLayer =
            asSpec [ countryBoundaries, geoshape [ maFill "#003cff", maStroke "blue", maStrokeWidth 0.25 ] ]

        dataLayer =
            asSpec [ countryBoundaries, joinData [], geoshape [ maFill "#ffffff", maStroke "white", maStrokeWidth 0.25 ] ]

    in
    toVegaLite
        [ configure (configuration (coView [ vicoStroke Nothing ]) [])
        , width 1000
        , height (1000/1.618)
        , projection [ prType equalEarth, prRotate 0 0 0 ]
        , layer [ boundaryLayer, dataLayer, circleMap ]
        ]
```

```elm {l}
displayBTTable : List String
displayBTTable =
    tableSummary 6 badTeethTable
```


```elm {l}
displayLocationTable : List String
displayLocationTable =
    tableSummary 6 locationLookup
```

```elm {l}
badTeethGeoTable : Table
badTeethGeoTable =
    innerJoin "CountryName"
        ( badTeethTable, "country" )
        ( locationLookup, "CountryName" )
```

```elm {l}
displayJoinedTable : List String
displayJoinedTable =
    badTeethGeoTable
        |> tableSummary 6
```

```elm { v hidden}
displayLeftDiff : List String
displayLeftDiff =
    leftDiff ( badTeethTable, "country" )
        ( locationLookup, "CountryName" )
        |> tableSummary -1
```

```elm {l}
displayRightDiff : List String
displayRightDiff =
    rightDiff ( badTeethTable, "country" )
        ( locationLookup, "CountryName" )
        |> tableSummary -1
```



```elm {l}

badTeethTable : Table
badTeethTable =
    """country,2004
Afghanistan,2.9
Albania,3.02
Algeria,2.3
Angola,1.7
Antigua and Barbuda,0.7
Argentina,3.4
Armenia,2.4
Australia,0.8
Austria,1
Bahamas,1.6
Bahrain,1.4
Bangladesh,1
Barbados,0.86
Belarus,2.7
Belgium,1.1
Belize,0.6
Benin,0.8
Bhutan,1.4
Bolivia,4.7
Bosnia and Herzegovina,4.8
Botswana,0.5
Brazil,2.8
Brunei,4.8
Bulgaria,4.4
Burkina Faso,0.7
Burundi,1
Cambodia,2.3
Cameroon,1.5
Canada,2.1
Central African Republic,4.1
Chile,3.4
China,1.03
Colombia,2.3
"Congo, Dem. Rep.",0.75
Costa Rica,2.3
Croatia,3.5
Cuba,1.4
Cyprus,1.14
Czech Republic,2.5
Denmark,0.8
Djibouti,0.9
Dominica,2
Dominican Republic,4.4
Ecuador,3
Egypt,1.18
El Salvador,1.4
Estonia,2.7
Ethiopia,1.55
Fiji,1.5
Finland,1.2
France,1.2
Gabon,4.4
Gambia,2.3
Georgia,2.4
Germany,0.7
Ghana,0.4
Greece,2.2
Grenada,2.2
Guatemala,5.2
Guinea-Bissau,0.5
Guyana,1.3
Haiti,0.65
Honduras,3.7
Hungary,3.3
Iceland,1.4
India,3.94
Indonesia,2.2
Iran,1.15
Iraq,1.7
Ireland,1.1
Israel,1.66
Italy,1.1
Jamaica,1.1
Japan,1.7
Jordan,3.3
Kazakhstan,2.1
Kenya,1.35
Kiribati,1
Kuwait,2.6
Kyrgyz Republic,3.1
Lao,2
Latvia,3.4
Lebanon,3.4
Lesotho,0.4
Liberia,0.4
Libya,1.14
Liechtenstein,3.4
Lithuania,3.6
Luxembourg,3
"Macedonia, FYR",3.03
Madagascar,3.1
Malawi,0.7
Malaysia,1.6
Maldives,2.1
Mali,2.2
Malta,1.6
Mauritania,2
Mauritius,4.9
Mexico,2
"Micronesia, Fed. Sts.",2.1
Moldova,2.3
Mongolia,1.9
Morocco,2.5
Mozambique,3.05
Myanmar,1.1
Namibia,1.2
Nepal,0.5
Netherlands,0.8
New Zealand,1.6
Nicaragua,1.5
Niger,1.3
Nigeria,0.46
North Korea,3
Norway,1.7
Oman,1.65
Pakistan,1.38
Panama,3.6
Papua New Guinea,1.7
Paraguay,3.8
Peru,2.9
Philippines,2.9
Poland,3.2
Portugal,1.5
Romania,2.8
Russia,2.9
Rwanda,0.3
Samoa,2.5
San Marino,3.7
Saudi Arabia,5.9
Senegal,1.2
Seychelles,1.5
Sierra Leone,1.3
Singapore,1
Slovenia,1.8
Solomon Islands,2.7
Somalia,1
South Africa,1.05
South Korea,3.1
Spain,1.12
Sri Lanka,1.4
Saint Kitts and Nevis,5.5
Saint Lucia,6
Saint Vincent and the Grenadines,3.2
Sudan,1.4
Suriname,1.9
Swaziland,0.9
Sweden,1
Switzerland,0.86
Syria,2.3
Tajikistan,1.2
Tanzania,0.3
Thailand,1.6
Togo,0.3
Tonga,3.1
Trinidad and Tobago,0.6
Tunisia,1.3
Turkey,2.7
Turkmenistan,2.6
Tuvalu,2
Uganda,0.9
Ukraine,4.4
United Arab Emirates,1.6
United Kingdom,0.7
United States,1.19
Uruguay,2.5
Uzbekistan,1.4
Vanuatu,1.2
Venezuela,2.1
Vietnam,1.9
Yemen,3.1
Zambia,2.3
Zimbabwe,1.3"""
        |> fromCSV
        |> renameColumn "2004" "badTeethPerChild"
```

```elm {l}
locationLookup : Table
locationLookup =
    """CountryName,CountryCode,Continent,latitude,longitude
Afghanistan,AF,Asia,33.93911,67.709953
Albania,AL,Europe,41.153332,20.168331
Algeria,DZ,Africa,28.033886,1.659626
American Samoa,AS,Oceania,-14.270972,-170.132217
Andorra,AD,Europe,42.546245,1.601554
Angola,AO,Africa,-11.202692,17.873887
Anguilla,AI,North America,18.220554,-63.068615
Antarctica,AQ,Antarctica,-75.250973,-0.071389
Antigua and Barbuda,AG,North America,17.060816,-61.796428
Argentina,AR,South America,-38.416097,-63.616672
Armenia,AM,Asia,40.069099,45.038189
Aruba,AW,North America,12.52111,-69.968338
Australia,AU,Oceania,-25.274398,133.775136
Austria,AT,Europe,47.516231,14.550072
Azerbaijan,AZ,Asia,40.143105,47.576927
Bahamas,BS,North America,25.03428,-77.39628
Bahrain,BH,Asia,25.930414,50.637772
Bangladesh,BD,Asia,23.684994,90.356331
Barbados,BB,North America,13.193887,-59.543198
Belarus,BY,Europe,53.709807,27.953389
Belgium,BE,Europe,50.503887,4.469936
Belize,BZ,North America,17.189877,-88.49765
Benin,BJ,Africa,9.30769,2.315834
Bermuda,BM,North America,32.321384,-64.75737
Bhutan,BT,Asia,27.514162,90.433601
Bolivia,BO,South America,-16.290154,-63.588653
Bosnia and Herzegovina,BA,Europe,43.915886,17.679076
Botswana,BW,Africa,-22.328474,24.684866
Bouvet Island,BV,Antarctica,-54.423199,3.413194
Brazil,BR,South America,-14.235004,-51.92528
British Indian Ocean Territory,IO,Asia,-6.343194,71.876519
Brunei,BN,Asia,4.535277,114.727669
Bulgaria,BG,Europe,42.733883,25.48583
Burkina Faso,BF,Africa,12.238333,-1.561593
Burundi,BI,Africa,-3.373056,29.918886
Cambodia,KH,Asia,12.565679,104.990963
Cameroon,CM,Africa,7.369722,12.354722
Canada,CA,North America,56.130366,-106.346771
Cape Verde,CV,Africa,16.002082,-24.013197
Cayman Islands,KY,North America,19.513469,-80.566956
Central African Republic,CF,Africa,6.611111,20.939444
Chad,TD,Africa,15.454166,18.732207
Chile,CL,South America,-35.675147,-71.542969
China,CN,Asia,35.86166,104.195397
Christmas Island,CX,Asia,-10.447525,105.690449
Cocos (Keeling) Islands,CC,Asia,-12.14,96.88
Colombia,CO,South America,4.570868,-74.297333
Comoros,KM,Africa,-11.875001,43.872219
"Congo, Republic",CG,Africa,-0.228021,15.827659
"Congo, Dem. Rep.",CD,Africa,-0.228021,15.827659
Cook Islands,CK,Oceania,-21.236736,-159.777671
Costa Rica,CR,North America,9.748917,-83.753428
Cote D'Ivoire,CI,Africa,7.539989,-5.54708
Croatia,HR,Europe,45.1,15.2
Cuba,CU,North America,21.521757,-77.781167
Cyprus,CY,Europe,35.126413,33.429859
Czech Republic,CZ,Europe,49.817492,15.472962
Denmark,DK,Europe,56.26392,9.501785
Djibouti,DJ,Africa,11.825138,42.590275
Dominica,DM,North America,15.414999,-61.370976
Dominican Republic,DO,North America,18.735693,-70.162651
Ecuador,EC,South America,-1.831239,-78.183406
Egypt,EG,Africa,26.820553,30.802498
El Salvador,SV,North America,13.794185,-88.89653
Equatorial Guinea,GQ,Africa,1.650801,10.267895
Eritrea,ER,Africa,15.179384,39.782334
Estonia,EE,Europe,58.595272,25.013607
Ethiopia,ET,Africa,9.145,40.489673
Falkland Islands (Malvinas),FK,South America,-51.796253,-59.523613
Faroe Islands,FO,Europe,61.892635,-6.911806
Fiji,FJ,Oceania,-16.578193,179.414413
Finland,FI,Europe,61.92411,25.748151
France,FR,Europe,46.227638,2.213749
French Guiana,GF,South America,3.933889,-53.125782
French Polynesia,PF,Oceania,-17.679742,-149.406843
French Southern Territories,TF,Antarctica,-43,67
Gabon,GA,Africa,-0.803689,11.609444
Gambia,GM,Africa,13.443182,-15.310139
Georgia,GE,Asia,32.9605,83.1132
Germany,DE,Europe,51.165691,10.451526
Ghana,GH,Africa,7.946527,-1.023194
Gibraltar,GI,Europe,36.137741,-5.345374
Greece,GR,Europe,39.074208,21.824312
Greenland,GL,North America,71.706936,-42.604303
Grenada,GD,North America,12.262776,-61.604171
Guadeloupe,GP,North America,16.995971,-62.067641
Guam,GU,Oceania,13.444304,144.793731
Guatemala,GT,North America,15.783471,-90.230759
Guernsey,GG,Europe,49.465691,-2.585278
Guinea,GN,Africa,9.945587,-9.696645
Guinea-Bissau,GW,Africa,11.803749,-15.180413
Guyana,GY,South America,4.860416,-58.93018
Haiti,HT,North America,18.971187,-72.285215
Heard Island and McDonald Islands,HM,Antarctica,-53.08181,73.504158
Holy See (Vatican City State),VA,Europe,41.911,12.452
Honduras,HN,North America,15.199999,-86.241905
"Hong Kong, China",HK,Asia,22.396428,114.109497
Hungary,HU,Europe,47.162494,19.503304
Iceland,IS,Europe,64.963051,-19.020835
India,IN,Asia,20.593684,78.96288
Indonesia,ID,Asia,-0.789275,113.921327
Iran,IR,Asia,32.427908,53.688046
Iraq,IQ,Asia,33.223191,43.679291
Ireland,IE,Europe,53.41291,-8.24389
Isle of Man,IM,Europe,54.236107,-4.548056
Israel,IL,Asia,31.046051,34.851612
Italy,IT,Europe,41.87194,12.56738
Jamaica,JM,North America,18.109581,-77.297508
Japan,JP,Asia,36.204824,138.252924
Jersey,JE,Europe,49.214439,-2.13125
Jordan,JO,Asia,30.585164,36.238414
Kazakhstan,KZ,Asia,48.019573,66.923684
Kenya,KE,Africa,-0.023559,37.906193
Kiribati,KI,Oceania,-3.370417,-168.734039
"Korea, Dem. Republic",KP,Asia,40,127
"Korea, Republic",KR,Asia,37.55,126.9667
Kuwait,KW,Asia,29.31166,47.481766
Kyrgyzstan,KG,Asia,41.20438,74.766098
Laos,LA,Asia,19.85627,102.495496
Latvia,LV,Europe,56.879635,24.603189
Lebanon,LB,Asia,33.854721,35.862285
Lesotho,LS,Africa,-29.609988,28.233608
Liberia,LR,Africa,6.428055,-9.429499
Libya,LY,Africa,25,17
Liechtenstein,LI,Europe,47.166,9.555373
Lithuania,LT,Europe,55.169438,23.881275
Luxembourg,LU,Europe,49.815273,6.129583
"Macao, China",MO,Asia,22.198745,113.543873
"Macedonia, FYR",MK,Europe,41.608635,21.745275
Madagascar,MG,Africa,-18.766947,46.869107
Malawi,MW,Africa,-13.254308,34.301525
Malaysia,MY,Asia,4.210484,101.975766
Maldives,MV,Asia,3.202778,73.22068
Mali,ML,Africa,17.570692,-3.996166
Malta,MT,Europe,35.937496,14.375416
Marshall Islands,MH,Oceania,7.131474,171.184478
Martinique,MQ,North America,14.641528,-61.024174
Mauritania,MR,Africa,21.00789,-10.940835
Mauritius,MU,Africa,-20.348404,57.552152
Mayotte,YT,Africa,-12.8275,45.166244
Mexico,MX,North America,23.634501,-102.552784
"Micronesia, Fed. Sts.",FM,Oceania,7.425554,150.550812
Moldova,MD,Europe,47.411631,28.369885
Monaco,MC,Europe,43.750298,7.412841
Mongolia,MN,Asia,46.862496,103.846656
Montenegro,ME,Europe,42.708678,19.37439
Montserrat,MS,North America,16.742498,-62.187366
Morocco,MA,Africa,31.791702,-7.09262
Mozambique,MZ,Africa,-18.665695,35.529562
Myanmar,MM,Asia,21.913965,95.956223
Namibia,NA,Africa,-22.95764,18.49041
Nauru,NR,Oceania,-0.522778,166.931503
Nepal,NP,Asia,28.394857,84.124008
Netherlands,NL,Europe,52.132633,5.291266
Netherlands Antilles,AN,North America,12.226079,-69.060087
New Caledonia,NC,Oceania,-20.904305,165.618042
New Zealand,NZ,Oceania,-40.900557,174.885971
Nicaragua,NI,North America,12.865416,-85.207229
Niger,NE,Africa,17.607789,8.081666
Nigeria,NG,Africa,9.081999,8.675277
Niue,NU,Oceania,-19.054445,-169.867233
Norfolk Island,NF,Oceania,-29.040835,167.954712
Northern Mariana Islands,MP,Oceania,17.33083,145.38469
Norway,NO,Europe,60.472024,8.468946
Oman,OM,Asia,21.512583,55.923255
Pakistan,PK,Asia,30.375321,69.345116
Palau,PW,Oceania,7.51498,134.58252
"Palestinian Territory, Occupied",PS,Asia,42.094445,17.266614
Panama,PA,North America,8.537981,-80.782127
Papua New Guinea,PG,Oceania,-6.314993,143.95555
Paraguay,PY,South America,-23.442503,-58.443832
Peru,PE,South America,-9.189967,-75.015152
Philippines,PH,Asia,12.879721,121.774017
Pitcairn,PN,Oceania,-24.703615,-127.439308
Poland,PL,Europe,51.919438,19.145136
Portugal,PT,Europe,39.399872,-8.224454
Puerto Rico,PR,North America,18.220833,-66.590149
Qatar,QA,Asia,25.354826,51.183884
Reunion,RE,Africa,-21.115141,55.536384
Romania,RO,Europe,45.943161,24.96676
Russia,RU,Asia,61.52401,105.318756
Rwanda,RW,Africa,-1.940278,29.873888
Saint BarthŽlemy,BL,North America,17.9,-62.833
"Saint Helena, Ascension and Tristan da Cunha",SH,Africa,-24.143474,-10.030696
Saint Kitts and Nevis,KN,North America,17.357822,-62.782998
Saint Lucia,LC,North America,13.909444,-60.978893
Saint Martin (French part),MF,North America,43.589046,5.885031
Saint Pierre and Miquelon,PM,North America,46.941936,-56.27111
Saint Vincent and the Grenadines,VC,North America,12.984305,-61.287228
Samoa,WS,Oceania,-13.759029,-172.104629
San Marino,SM,Europe,43.94236,12.457777
Sao Tome and Principe,ST,Africa,0.18636,6.613081
Saudi Arabia,SA,Asia,23.885942,45.079162
Senegal,SN,Africa,14.497401,-14.452362
Serbia,RS,Europe,44.016521,21.005859
Serbia and Montenegro,RS,Europe,44.016521,21.005859
Seychelles,SC,Africa,-4.679574,55.491977
Sierra Leone,SL,Africa,8.460555,-11.779889
Singapore,SG,Asia,1.352083,103.819836
Slovak republic,SK,Europe,48.669026,19.699024
Slovenia,SI,Europe,46.151241,14.995463
Solomon Islands,SB,Oceania,-9.64571,160.156194
Somalia,SO,Africa,5.152149,46.199616
South Africa,ZA,Africa,-30.559482,22.937506
South Georgia and the South Sandwich Islands,GS,Antarctica,-54.429579,-36.587909
Spain,ES,Europe,40.463667,-3.74922
Sri Lanka,LK,Asia,7.873054,80.771797
Sudan,SD,Africa,12.862807,30.217636
Suriname,SR,South America,3.919305,-56.027783
Svalbard and Jan Mayen,SJ,Europe,77.553604,23.670272
Swaziland,SZ,Africa,-26.522503,31.465866
Sweden,SE,Europe,60.128161,18.643501
Switzerland,CH,Europe,46.818188,8.227512
Syria,SY,Asia,34.802075,38.996815
"Taiwan, Province of China",TW,Asia,23.69781,120.960515
Tajikistan,TJ,Asia,38.861034,71.276093
Tanzania,TZ,Africa,-6.369028,34.888822
Thailand,TH,Asia,15.870032,100.992541
Timor-Leste,TL,Oceania,-8.874217,125.727539
Togo,TG,Africa,8.619543,0.824782
Tokelau,TK,Oceania,-8.967363,-171.855881
Tonga,TO,Oceania,-21.178986,-175.198242
Trinidad and Tobago,TT,North America,10.691803,-61.222503
Tunisia,TN,Africa,33.886917,9.537499
Turkey,TR,Asia,38.963745,35.243322
Turkmenistan,TM,Asia,38.969719,59.556278
Turks and Caicos Islands,TC,North America,21.694025,-71.797928
Tuvalu,TV,Oceania,-7.109535,177.64933
Uganda,UG,Africa,1.373333,32.290275
Ukraine,UA,Europe,48.379433,31.16558
United Arab Emirates,AE,Asia,23.424076,53.847818
United Kingdom,GB,Europe,52.378051,-1.435973
United States,US,North America,37.09024,-95.712891
United States Minor Outlying Islands,UM,Oceania,24.747346,-167.594906
Uruguay,UY,South America,-32.522779,-55.765835
Uzbekistan,UZ,Asia,41.377491,64.585262
Vanuatu,VU,Oceania,-15.376706,166.959158
Venezuela,VE,South America,6.42375,-66.58973
Vietnam,VN,Asia,14.058324,108.277199
"Virgin Islands, British",VG,North America,18.335765,-64.896335
Virgin Islands (U.S.),VI,North America,18.335765,-64.896335
Wallis and Futuna,WF,Oceania,-13.768752,-177.156097
West Bank and Gaza,PS,Asia,32.33,35
Western Sahara,EH,Africa,24.215527,-12.885834
Yemen,YE,Asia,15.552727,48.516388
Zambia,ZM,Africa,-13.133897,27.849332
Zimbabwe,ZW,Africa,-19.015438,29.154857"""
        |> fromCSV
```
