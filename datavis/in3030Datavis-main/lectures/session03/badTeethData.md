---
id: litvis

narrative-schemas:
  - ../narrative-schemas/teaching.yml

elm:
  dependencies:
    gicentre/elm-vegalite: latest
    gicentre/tidy: latest
---

@import "../css/datavis.less"

```elm {l=hidden}
import Tidy exposing (..)
import VegaLite exposing (..)
```

## Gapminder datasets

[Gapminder](https://www.gapminder.org/data/) contains a wealth of datasets relating to global development. Here we extract data on the average number of bad teeth in 12 year old children in 2004 as one measure of public health (just enter "bad teeth" in the [lower query area](https://www.gapminder.org/data/) if you would like to retrieve the data yourself).

The data were copied directly from CSV files extracted from the Gapminder site. The first few rows of the table are shown below:

```elm {m}
displayBTTable : List String
displayBTTable =
    tableSummary 6 badTeethTable
```

## Location dataset

In order to map the global development data, we need to know the locations of the countries listed. Below is a 'gazetteer' that provides the longitude and latitude for each country centroid. The dataset is derived independently of the Gapminder one, but uses country name as a common link with the other dataset.

```elm {m}
displayLocationTable : List String
displayLocationTable =
    tableSummary 6 locationLookup
```

Note the convention when using latitude and longitude is that the northern hemisphere has latitudes between 0 (equator) and 90 (north pole), and the southern hemisphere latitudes between 0 (equator) and -90 (south pole). Longitude varies from 0 (Greenwich meridian) to -180 going west and +180 going east from the Greenwich meridian.

## Joining Tables

We can combine the bad teeth and location lookup into a single table, matching by country name with an [inner join from the Tidy package](https://package.elm-lang.org/packages/gicentre/tidy/latest/Tidy#innerJoin). That is, combine the rows of both tables where `country` in the first table matches `CountryName` in the second table:

```elm {l}
badTeethGeoTable : Table
badTeethGeoTable =
    innerJoin "CountryName"
        ( badTeethTable, "country" )
        ( locationLookup, "CountryName" )
```

```elm {m}
displayJoinedTable : List String
displayJoinedTable =
    badTeethGeoTable
        |> tableSummary 6
```

Note that the number of rows in the two original tables and the joined table are different (172, 247 and 168 respectively). To explore why this is the case we can examine the values that appear in the original tables that do no appear in the joined one. We can do this with Tidy's [leftDiff](https://package.elm-lang.org/packages/gicentre/tidy/latest/Tidy#leftDiff) and [rightDiff](https://package.elm-lang.org/packages/gicentre/tidy/latest/Tidy#rightDiff) table comparison functions:

### Values in badTeeth table but not in country lookup

These are bad teeth data for countries for which we do not have a location. We may wish to rename the country reference so they match those in the country lookup table.

```elm {m}
displayLeftDiff : List String
displayLeftDiff =
    leftDiff ( badTeethTable, "country" )
        ( locationLookup, "CountryName" )
        |> tableSummary -1
```

### Values in country lookup table but not in badTeeth

These are countries for which we have no bad teeth data. In this case, we don't need to worry about them when mapping bad teeth, but it can be a useful reminder that sometimes knowing what is _not_ in your dataset is as important as knowing what is included.

```elm {m}
displayRightDiff : List String
displayRightDiff =
    rightDiff ( badTeethTable, "country" )
        ( locationLookup, "CountryName" )
        |> tableSummary -1
```

---

```elm {l=hidden}
pcdataTable : Table
pcdataTable = """geo,name,1990,1991,1992,1993,1994,1995,1996,1997,1998,1999,2000,2001,2002,2003,2004,2005,2006
afg,Afghanistan,,,,,,,,,,,,,,,,0.28,0.32
ago,Angola,,,,,,,,0.06,0.08,0.09,0.11,0.12,0.18,,,0.59,0.7
alb,Albania,,,,,,,0.16,0.32,0.49,0.65,0.82,0.98,1.17,1.36,1.54,1.73,3.81
are,UAE,,,2.89,3.56,4.16,4.73,6.23,7.38,8.73,9.87,12.32,12.04,11.98,16.12,19.84,23.36,30.06
arg,Argentina,0.72,0.88,0.99,1.36,3.44,3.57,4.15,4.78,5.3,5.75,6.94,7.78,7.97,8.16,8.34,9.03,
arm,Armenia,,,,,,,,0.29,0.48,0.65,0.81,1.14,1.97,3.39,6.61,9.85,
atg,Antigua and Barbuda,,,,,,,,,,,,10.31,11.44,12.56,13.66,14.85,21.21
aus,Australia,15.15,16.22,18.59,20.92,24.19,27.75,29.18,33.17,37.06,42.45,47.19,51.83,56.89,60.83,,,
aut,Austria,6.47,7.7,8.91,10.08,11.25,16.16,17.34,21.02,23.49,28.43,35.82,41.93,47.98,55.22,57.87,61.01,
aze,Azerbaijan,,,,,,,,,,,,0.7,1.02,1.49,1.78,2.31,2.09
bdi,Burundi,,,,,,,,,,,0.06,0.06,0.06,0.18,0.47,0.73,0.83
bel,Belgium,8.79,9.95,11.96,13.91,15.84,17.76,19.17,20.57,21.48,21.9,22.32,23.23,27.04,31.8,34.88,37.95,42.16
ben,Benin,,,,,,0.05,0.06,0.08,0.1,0.13,0.14,0.15,0.2,0.33,0.37,0.38,0.57
bfa,Burkina Faso,0.01,,,0.02,0.02,0.03,0.05,0.08,0.09,0.11,0.13,0.26,0.42,0.48,0.55,0.6,0.66
bgd,Bangladesh,,,,,,,,0.02,0.1,0.1,0.16,0.19,0.34,0.77,1.19,1.59,2.42
bgr,Bulgaria,,,1.05,1.18,1.43,1.69,1.95,2.21,2.47,2.73,4.52,4.78,5.13,5.51,5.93,,
bhr,Bahrain,,,,,,5.01,6.63,8.04,9.37,14.16,14.14,14.6,15.38,16.15,16.9,17.62,18.28
bhs,Bahamas,,,,,,,,,,,,,9.03,9.86,10.67,12.38,
bih,Bosnia and Herzegovina,,,,,,,,,,,,3.67,3.98,4.39,4.91,5.43,6.19
blr,Belarus,,,,,,,,,,,,,,,,0.81,
blz,Belize,,,,,,2.8,4.55,6.65,8.66,10.56,12.38,13.32,13.81,14.29,14.75,15.2,15.63
bol,Bolivia,,0.22,0.24,0.28,0.3,0.33,0.37,0.38,0.75,1.23,1.68,2,2.19,2.26,2.33,2.4,
bra,Brazil,0.3,0.43,0.62,0.83,1.13,1.67,2.08,2.53,2.96,3.56,4.89,6.12,7.27,8.63,13.05,16.09,
brb,Barbados,,,,,,5.72,6.09,6.82,7.56,7.91,8.27,9.37,10.47,11.56,12.64,14.84,
brn,Brunei,,,1.1,1.79,2.78,3.73,4.3,4.83,5.35,6.14,6.9,7.32,7.73,8.11,8.48,8.83,
btn,Bhutan,,,,,,,,,0.14,0.16,0.26,0.35,0.49,0.48,0.52,0.6,1.79
bwa,Botswana,,,,,0.63,0.93,1.21,1.78,2.34,2.88,3.42,3.68,3.95,4.23,4.52,4.87,5.11
caf,Central African Republic,,,,,,,,,0.1,0.13,0.16,0.18,0.21,0.25,0.28,0.3,
can,Canada,10.47,12.48,14.44,17.07,19.65,21.84,24.67,27.46,31.2,36.51,42.03,45.82,48.86,52.11,70.06,87.69,94.58
che,Switzerland,8.78,10.9,13.02,17.28,22.95,28.56,34.11,39.59,42.21,46.22,65.57,68.7,71.57,75.15,84.33,88.66,88.3
chl,Chile,0.93,1.31,1.68,2.13,2.61,3.29,3.82,4.4,6.23,7.58,9.21,10.52,11.38,12.54,13.26,14.11,
chn,China,0.04,0.07,0.09,0.12,0.17,0.23,0.37,0.6,0.89,1.23,1.62,1.95,2.75,3.88,4.05,4.83,5.6
civ,Cote d'Ivoire,,,,,,,0.13,0.32,0.41,0.49,0.54,0.69,0.89,1.14,1.47,1.78,
cmr,Cameroon,,,,,,0.15,0.18,0.22,0.25,0.27,0.34,0.4,0.58,0.76,1,1.23,
cod,"Congo, Dem. Rep.",,,,,,,,,,,,0.01,0.02,0.02,0.02,0.02,
cog,"Congo, Rep.",,,,,,,,,0.28,0.3,0.32,0.34,0.36,0.4,0.44,0.48,
col,Colombia,,,0.88,1.05,1.32,1.63,2.34,3.04,3.19,3.38,3.56,3.62,3.68,3.77,3.91,4.15,5.38
com,Comoros,,,,,,0.03,,,0.23,0.29,0.43,0.56,0.57,0.61,0.64,0.68,
cpv,Cape Verde,,,,,,,,0.36,1.16,4.54,5.55,6.5,7.41,8.48,9.69,10.85,11.96
cri,Costa Rica,,,,,,,,6.84,8,10.42,15.27,17.44,19.94,21.79,21.87,23.11,
cub,Cuba,,,,,,,,0.55,0.63,0.99,1.21,1.97,2.23,2.41,2.67,3.35,3.54
cyp,Cyprus,0.73,1.45,2.15,2.82,3.47,4.79,6.74,9.96,11.77,16.76,19.08,21.34,23.92,26.82,30.15,33.4,38.36
cze,Czech Republic,1.16,1.45,2.42,2.91,4.36,5.32,6.78,8.24,9.71,10.7,12.17,14.63,17.57,20.51,23.95,27.4,
deu,Germany,8.18,9.39,10.94,12.61,15.13,17.88,20.87,23.88,27.86,29.66,33.57,37.99,43.15,48.44,54.45,60.47,65.28
dji,Djibouti,0.18,,,,,0.66,0.72,0.77,0.82,0.87,0.91,0.95,1.33,1.9,2.18,2.4,
dma,Dominica,,,,,,,,,,6.46,7.07,7.69,8.95,12.13,16.55,,
dnk,Denmark,11.48,13.39,15.48,17.93,19.21,26.78,30.48,36.04,37.77,45.13,50.57,54.1,57.63,61.4,65.44,69.46,72.75
dom,Dominican Republic,,,,,,,,,,,,2.03,2.11,2.2,2.28,2.31,3
dza,Algeria,0.1,0.15,0.18,0.22,0.26,0.3,0.45,0.48,0.54,0.6,0.66,0.71,0.77,0.83,0.9,1.07,
ecu,Ecuador,,0.19,0.37,0.64,0.98,1.32,1.51,1.7,1.88,2.06,2.23,2.4,3.18,4.2,5.55,6.55,12.74
egy,Egypt,,,,,0.32,0.41,0.56,0.71,0.93,1.14,1.19,1.46,1.6,2.81,3.17,3.65,4.19
eri,Eritrea,,,,,,,,,,0.16,0.17,0.19,0.26,0.3,0.35,0.57,0.66
esp,Spain,2.8,3.3,3.79,4.28,4.77,6.01,7.75,9.47,10.69,11.87,17.19,21.89,19.16,22.18,25.69,27.87,36.88
est,Estonia,,,,,,,7.02,9.96,11.87,14.15,16.09,18.43,21.14,44.36,46.44,48.88,51.32
eth,Ethiopia,,,,,,,,,0.05,0.07,0.09,0.11,0.14,0.2,0.3,0.39,0.55
fin,Finland,10.03,11.38,12.91,14.23,15.93,23.49,27.31,31.13,34.94,36.02,39.6,42.39,44.19,46.07,48.04,50.01,
fji,Fiji,,,,,,,,,4.03,4.24,4.44,4.64,4.84,5.04,5.23,5.9,
fra,France,7.05,7.36,10.81,11.62,13.46,14.6,16.08,19.23,23.04,26.55,30.23,32.77,34.64,41.66,49.79,57.86,65.87
fsm,"Micronesia, Fed. Sts.",,,,,,,,,,,,1.3,1.85,2.76,4.56,5.43,
gab,Gabon,,,,0.09,0.28,0.54,0.61,0.72,0.82,0.88,0.94,1.54,1.89,2.24,2.94,3.25,3.34
gbr,UK,10.92,12.65,14.71,16.76,17.22,20.46,21.95,24.28,27.29,30.79,34.41,37.37,40.58,44.06,60.34,76.52,81.21
geo,Georgia,,,,,,,,,,2.09,2.37,3.06,3.38,3.77,4.25,4.7,
gha,Ghana,,,0.03,0.06,0.09,0.11,0.14,0.16,0.21,0.26,0.3,0.34,0.4,0.45,0.52,0.58,
gin,Guinea,,,,,,0.13,0.19,0.25,0.31,0.32,0.34,0.37,0.48,0.48,0.48,0.48,
gmb,Gambia,,,,,0.03,0.06,0.17,0.25,0.32,0.78,1.14,1.25,1.36,1.46,1.56,1.65,2.02
gnb,Guinea-Bissau,,,,,,,,,,,,0.18,0.21,0.2,0.19,0.19,
gnq,Equatorial Guinea,,,,,,,,,0.23,0.23,0.45,0.54,0.74,1.04,1.42,1.79,
grc,Greece,1.72,1.95,2.22,2.53,2.84,3.28,3.44,4.35,5.06,5.86,6.83,7.81,8.15,8.51,8.88,9.17,9.38
grd,Grenada,,,,,,,,,9.91,10.86,11.81,12.78,13.75,14.72,15.65,,
gtm,Guatemala,,,,0.1,0.21,0.3,0.49,0.67,0.84,1.01,1.16,1.31,1.48,1.67,2.03,2.08,
guy,Guyana,,,,,,,,,2.71,2.83,2.96,3.08,3.21,3.47,3.6,3.86,
hnd,Honduras,,,,,,,,0.34,0.82,0.96,1.09,1.22,1.35,1.45,1.56,1.43,1.64
hrv,Croatia,,1.54,1.63,1.73,1.82,2.14,3.22,4.33,5.47,6.62,11.08,13.78,16.87,17.69,,,
hti,Haiti,,,,,,,,,,,,0.16,0.17,0.18,0.19,0.19,
hun,Hungary,0.96,1.16,1.93,2.71,3.39,3.87,4.36,5.73,6.42,7.32,8.51,9.31,10.81,12.55,14.58,14.42,18.32
idn,Indonesia,0.11,0.14,0.2,0.27,0.37,0.5,0.66,0.8,0.83,0.92,1,1.09,1.17,1.27,1.37,1.47,2
ind,India,0.03,0.04,0.05,0.06,0.09,0.13,0.16,0.21,0.27,0.33,0.45,0.58,0.71,0.88,1.2,1.54,2.76
irl,Ireland,8.54,10.22,11.6,13.5,15.64,18.29,20.89,23.98,27.25,31.47,35.78,38.83,42.06,45.52,49.29,52.99,58.91
irn,Iran,,,,,1.3,2.41,3.16,3.9,4.62,5.33,6.03,6.72,7.25,8.8,10.68,,10.53
irq,Iraq,,,,,,,,,,,,,0.75,,,,
isl,Iceland,3.92,7.77,11.54,13.34,16.99,20.56,25.91,29.31,32.64,35.91,39.11,42.25,45.35,46.31,47.27,48.21,53.85
isr,Israel,6.65,7.51,8.28,8.97,10.58,13.96,16.27,19.37,20.63,22.85,26.13,25.74,25.37,25.02,,,
ita,Italy,3.7,4.58,5.45,6.13,7.17,8.38,9.23,11.31,13.2,15.62,17.85,19.55,22.5,26.71,31.28,36.99,
jam,Jamaica,,,,,0.35,0.52,0.8,1.98,3.92,4.28,4.64,5,5.39,5.82,6.29,6.75,
jor,Jordan,,,,,0.73,0.82,0.9,1.09,1.63,1.86,3.02,3.32,3.8,4.53,5.39,6.23,6.34
jpn,Japan,5.99,6.53,6.91,7.78,9.19,12.03,16.21,20.22,23.72,28.64,31.49,35.82,38.19,40.72,,,
ken,Kenya,0.03,0.04,0.05,0.05,0.06,0.07,0.18,0.26,0.34,0.42,0.49,0.56,0.64,0.92,1.18,1.44,
kgz,Kyrgyz Republic,,,,,,,,,,,0.52,1.27,1.27,1.46,1.67,1.9,
khm,Cambodia,,,,,,0.04,0.06,0.08,0.09,0.1,0.12,0.15,0.2,0.24,0.28,0.31,0.33
kir,Kiribati,,,,,,,,,0.7,0.8,0.89,0.98,1.07,1.05,1.03,,
kna,St. Kitts and Nevis,,,,,,,,,12.44,14.9,17.3,19.62,21.85,24,26.07,,
kor,South Korea,3.72,4.54,5.72,6.91,8.69,10.79,13.88,15.14,17.92,24.81,39.79,47.82,49.72,51.09,52.17,53.72,54.44
kwt,Kuwait,0.42,1.34,2.68,3.79,4.89,5.6,7.24,8.24,9.72,10.96,11.21,11.62,11.69,15.84,17.27,22.33,
lao,Lao,,,,,,,0.1,0.16,0.2,0.23,0.27,0.3,0.33,0.35,0.38,1.69,
lbn,Lebanon,,,,,1.29,1.57,2.31,3.04,3.75,4.46,5.15,7.28,8.65,9.99,11.3,11.45,11.62
lby,Libya,,,,,,,,,,,,2.4,2.36,2.31,2.26,2.22,
lca,St. Lucia,,,,0.04,0.06,,,,13.15,13.7,14.24,14.77,15.29,15.8,16.3,,
lka,Sri Lanka,0.02,0.03,0.05,0.07,0.09,0.11,0.31,0.39,0.46,0.53,0.68,0.87,1.24,1.59,2.57,3.54,
lso,Lesotho,,,,,,,,,,,,0.06,0.19,0.22,0.27,0.28,
ltu,Lithuania,,,,,0.55,0.66,2.78,3.5,5.64,6.25,6.86,7.47,10.96,13.03,15.48,17.95,18.13
lux,Luxembourg,,,,,,,37.7,38.35,38.99,39.61,45.95,52.13,59.26,61.8,62.09,62.38,67.54
lva,Latvia,,,,,0.31,0.8,2.03,4.11,6.22,8.37,14.33,15.28,17.07,18.71,21.61,24.53,32.59
mar,Morocco,,,,0.23,0.26,0.31,0.36,0.47,0.71,1.04,1.2,1.35,1.66,1.96,2,2.37,2.99
mco,Monaco,,,,,,,,,,,23.97,26.67,29.31,34.8,40.16,42.55,45.07
mda,Moldova,,,,,,0.21,0.25,0.39,0.65,0.82,1.49,1.64,1.81,2.01,2.66,8.27,10.11
mdg,Madagascar,,,,,,,,0.14,0.16,0.19,0.22,0.24,0.41,0.45,0.5,0.55,
mdv,Maldives,,,,,,1.19,1.54,1.87,2.18,2.66,3.45,5.03,6.54,8.62,11.21,13.67,20.08
mex,Mexico,0.81,1.05,1.48,1.79,2.31,2.59,3.08,3.35,3.6,4.36,5.69,6.8,8.11,9.58,10.61,13.08,13.85
mhl,Marshall Islands,,0.01,0.02,0.02,0.02,0.03,0.04,0.98,1.96,2.92,3.84,4.68,5.43,6.96,8.37,,
mkd,North Macedonia,,,,,,,,,,,,3.57,4.65,5.82,6.89,22.17,26.51
mli,Mali,,,,,,0.03,0.05,0.07,0.08,0.1,0.11,0.12,0.16,0.27,0.34,0.44,0.57
mlt,Malta,1.39,2.75,4.09,5.39,6.68,7.94,10.5,13.02,15.51,17.98,20.42,22.84,,,,,
mmr,Myanmar,,,,,,,,,,0.11,0.21,0.31,0.51,0.61,0.65,0.79,0.88
mng,Mongolia,,,,,,0.31,0.41,0.54,0.74,0.97,1.28,1.66,2.7,7.36,11.93,12.85,13.44
moz,Mozambique,,,,,,,0.09,0.18,0.23,0.29,0.33,0.38,0.44,0.5,0.58,1.43,
mrt,Mauritania,,,,,,,0.55,0.58,0.6,0.78,0.95,0.99,1.03,1.21,1.41,2.56,4.4
mus,Mauritius,0.38,1.03,1.39,1.37,1.8,3.2,5.27,7.83,8.61,9.37,10.12,10.85,14.88,15.55,16.22,16.87,17.52
mwi,Malawi,,,,,,,,,0.07,0.09,0.1,0.11,0.12,0.13,0.16,0.19,
mys,Malaysia,0.84,1.26,2.18,2.59,3.23,3,3.64,4.81,6.19,8.01,9.57,12.77,15.02,17.19,19.68,22.09,23.41
nam,Namibia,,,,,,,1.17,1.71,2.21,2.7,3.96,5.33,6.79,9.62,10.95,12.26,19.49
ner,Niger,,,,,,,,0.02,0.03,0.04,0.04,0.05,0.06,0.06,0.07,0.07,
nga,Nigeria,,,,0.41,0.43,0.48,0.52,0.55,0.58,0.61,0.64,0.66,0.69,0.68,0.67,0.91,
nic,Nicaragua,,,,0.7,0.8,1.01,1.2,1.61,1.89,2.06,2.42,2.57,2.91,3.28,3.72,4.01,
nld,Netherlands,9.36,11.29,13.2,14.42,16.93,20.05,23.15,28.13,32.43,36.05,39.63,43.17,47.04,51.26,68.47,85.54,91.22
nor,Norway,,14.55,16.27,18.94,22.99,27.37,31.73,35.98,40.49,44.7,48.87,50.79,52.83,54.97,57.2,59.41,63.13
npl,Nepal,,,,0.05,0.07,0.12,0.16,0.2,0.21,0.25,0.29,0.32,0.33,0.38,0.44,0.49,
nzl,New Zealand,,9.63,11.69,14.32,17.99,21.87,24.36,26.83,29.3,33.03,36.14,38.89,41.79,44.88,48.23,51.56,54.15
omn,Oman,0.16,0.21,0.3,0.78,0.8,0.92,1.12,1.52,2.12,2.71,3.28,3.44,3.81,4.22,4.66,5.06,6.89
pak,Pakistan,0.13,0.17,0.21,0.25,0.28,0.36,0.36,0.36,0.41,0.42,0.41,0.41,0.46,,,,
pan,Panama,,,,,,,,,2.64,3.11,3.56,3.66,3.75,3.85,4.09,4.56,
per,Peru,,,,,,1.47,1.86,2.31,2.99,3.52,4.05,4.74,5.23,6.63,8.34,10.01,
phl,Philippines,0.34,0.42,0.52,0.63,0.79,0.96,1.16,1.36,1.51,1.7,1.95,2.2,2.8,3.55,4.51,5.44,7.46
png,Papua New Guinea,,,,,,,,,3.96,4.64,5.28,5.54,5.8,6.06,6.36,6.64,
pol,Poland,0.79,0.97,1.3,1.77,2.21,2.85,3.11,3.88,4.91,6.21,6.91,8.54,10.56,14.2,11.72,13.88,16.77
prt,Portugal,2.6,3.01,3.51,4,4.3,5.48,6.66,7.33,7.99,9.14,10.27,11.77,13.49,13.46,13.43,15.31,16.3
pry,Paraguay,,,,,,,,,0.96,1.12,1.28,2.68,3.48,4.54,5.92,7.47,
pse,Palestine,,,,,,,,,,,,3.28,3.71,4.11,4.71,5.27,
qat,Qatar,,,,,4.85,5.71,6.53,10.97,12.5,13.81,14.84,15.57,16.03,16.5,17.12,17.84,18.71
rou,Romania,0.22,0.43,0.65,0.87,1.1,1.32,1.55,1.78,2.15,2.7,3.22,3.63,8.2,9.6,11.24,12.9,14.79
rus,Russia,0.34,0.44,0.64,0.79,1.15,1.75,2.37,2.98,3.46,3.74,6.35,7.54,8.95,8.99,10.42,12.15,13.33
rwa,Rwanda,,,,,,,,,,,,0.12,0.12,0.14,0.17,0.21,0.3
sau,Saudi Arabia,2.32,2.42,2.42,2.42,2.96,3.48,3.91,4.31,4.93,5.74,6.05,10.41,10.57,11.15,11.69,12.82,13.89
sdn,Sudan,,,,,0.02,0.03,0.07,0.1,0.17,0.26,0.3,0.34,0.58,1,1.71,8.97,11.45
sen,Senegal,0.23,0.3,0.37,0.44,0.51,0.66,0.85,1.04,1.22,1.39,1.55,1.7,1.84,1.98,2.13,2.14,
sgp,Singapore,6.63,7.43,9.43,10.69,14.82,20.13,26.48,33.49,37.99,43.33,48.31,51.26,55.97,60.19,64.36,68.43,72.61
slb,Solomon Islands,,,,,,,,2.34,2.53,3.44,3.82,3.95,4.07,4.19,4.29,4.6,
slv,El Salvador,,,,,,,,,,1.62,1.91,2.19,2.45,3.31,4.44,5.09,
smr,San Marino,,,,,,,,,,71.14,75.89,75.33,74.81,79.91,86.06,86.74,90.56
som,Somalia,,,,,,,,,,,,0.07,0.2,0.32,0.63,0.91,
srb,Serbia,,,,,,,,,,,,,,,,,16.19
stp,Sao Tome and Principe,,,,,,,,,,,,0.98,1.37,2.01,3.27,3.83,
sur,Suriname,,,,,,,,,,,,4.57,4.54,4.51,4.48,4.45,
svk,Slovak Republic,,,,,2.81,4.1,4.65,6.96,8.72,10.93,13.7,14.81,18.7,23.51,29.49,35.72,42.96
svn,Slovenia,,3.36,4.37,5.12,7.66,10.18,12.71,19.05,21.34,25.42,27.86,27.96,30.5,33.04,35.79,41.08,41.51
swe,Sweden,10.52,12.77,13.83,14.88,18.21,24.92,29.38,33.86,39.5,45.12,50.69,56.17,62.2,68.83,76.17,83.48,88.2
swz,Eswatini,,,,,,,,,,,1.17,1.55,2.42,2.9,3.48,4.07,4.08
syc,Seychelles,,,,,,,,,12.44,13.03,14.25,15.43,16.58,17.69,18.77,19.84,20.91
syr,Syria,,,,,0.56,0.68,0.86,1.09,1.25,1.4,1.49,1.57,1.87,2.76,3.23,4.2,6.66
tcd,Chad,,,,,,,,,0.1,0.13,0.13,0.14,0.15,0.15,0.16,0.16,
tgo,Togo,,,,,,0.33,0.43,0.52,0.6,0.96,1.86,2.17,2.64,2.74,2.86,3.01,
tha,Thailand,0.42,0.54,0.8,1,1.18,1.39,1.69,2.01,2.16,2.27,2.79,3.23,3.93,4.79,5.83,6.86,
tjk,Tajikistan,,,,,,,,,,,,,,,0.25,1.3,
tkm,Turkmenistan,,,,,,,,,,,,1.53,1.66,1.81,2.35,7.2,
ton,Tonga,,,,,,,,0.61,0.81,1.1,1.3,1.39,1.98,2.95,4.9,5.86,
tto,Trinidad and Tobago,,0.41,0.81,1.21,1.6,1.99,2.76,3.93,4.7,5.47,6.23,6.98,6.96,7.94,8.91,9.88,17.42
tun,Tunisia,0.26,0.29,0.35,0.41,,,,1.39,1.65,2.08,2.17,2.64,3.43,4.11,4.72,5.62,6.22
tur,Turkey,0.52,0.65,0.88,1.13,1.28,1.47,1.73,2,2.57,3.28,3.66,3.9,4.27,4.68,5.13,5.56,5.93
tuv,Tuvalu,,,,,,,,,,,,1.07,1.75,2.51,4.04,8.05,
tza,Tanzania,,,,,,,,0.15,0.17,0.24,0.29,0.34,0.4,0.54,0.74,0.93,
uga,Uganda,,,,,,0.05,0.09,0.14,0.18,0.23,0.25,0.28,0.32,0.38,0.43,1.04,1.67
ukr,Ukraine,0.19,0.27,0.38,0.58,0.7,0.83,1,1.18,1.41,1.61,1.81,1.89,1.98,2.36,2.82,3.89,4.61
ury,Uruguay,,,,,,2.18,3.7,6.12,9.11,9.95,10.47,10.99,11.5,12,12.5,12.99,
usa,USA,21.21,22.85,24.71,26.61,29.06,32.01,35.45,39.57,44.55,50.13,56.66,62.02,,,75.76,77.26,79.89
uzb,Uzbekistan,,,,,,,,,,,,,,1.58,2.2,2.82,3.08
vct,St. Vincent and the Grenadines,,,,,,,,,8.71,9.54,10.35,11.15,11.95,12.73,13.51,13.86,
ven,Venezuela,1.01,1.24,1.45,1.89,2.31,2.72,3.1,3.48,3.83,4.18,4.5,5.22,6.06,7.03,8.16,9.25,
vnm,Vietnam,,,0.01,0.03,0.07,0.14,0.27,0.4,0.52,0.64,0.76,0.88,0.99,1.96,3.99,6.9,9.51
vut,Vanuatu,,,,,,,,0.72,0.82,1.07,1.25,1.33,1.51,1.48,1.45,1.42,
wsm,Samoa,,,,,,0.06,0.18,0.29,0.46,0.51,0.56,0.61,0.66,1.1,1.52,1.89,2.34
yem,Yemen,,,,,,,0.09,0.12,0.15,0.17,0.2,0.2,0.76,1.02,1.48,1.91,2.77
zaf,South Africa,0.68,0.88,1.13,1.4,2.14,2.63,3.34,4.13,5.19,5.78,6.36,6.72,7.09,7.49,7.92,8.36,
zmb,Zambia,,,,,,,,,0.58,0.62,0.65,0.69,0.72,0.84,0.98,1.12,
zwe,Zimbabwe,0.02,0.05,0.12,0.16,0.19,0.28,0.67,0.9,1.05,1.2,1.55,1.58,4.69,4.82,5.41,6.53,6.61
"""
    |> fromCSV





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
