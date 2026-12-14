# Synthetic evening series

The CSV records two hand-authored air-temperature series in degrees Celsius for ten local times at half-hour intervals. Both sites and all temperatures are fictional. The scenario assigns sunset to 19:00. The values demonstrate immediate evening cooling at a promenade and slower cooling at an inland square. They do not represent weather observations or model estimates.

The 30°C comparison is an illustrative threshold. A site's first sub-30 reading is the first CSV row whose temperature is strictly below 30°C. Timing is reported at sample resolution. The true instant of passage between adjacent readings is unspecified. Any line between samples helps track the series.

Edit `evening.csv` to change the readings. `time` uses 24-hour local clock notation, `promenade_C` refers to the riverside site and `square_C` to the inland site.
