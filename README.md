# SolarSync Smart-Watch Faces

I spent a fair amount of time looking for the perfect watch face for my smartwatch. There were many that I tried, and many features that I liked, but the faces that had ALL the features I loved were not free or open source. So, I created my own! I hope you enjoy these, and feel free to make your own mods on [Facer.io](https://www.facer.io/watchface/WGaLd8kY6B)! 😊

SolarSync smart-watch faces combine essential daily stats with natural cycles to help you stay informed throughout your day. These watch faces display sunrise and sunset times, moon phases, and the sun’s position, giving you a sense of how much daylight remains. Additionally, SolarSync displays your steps, heart rate, weather, remaining battery, and more — all in a clean and battery-efficient design.


## Description

SolarSync is designed for those who want to stay in tune with the natural rhythms of the day and their wellness. With real-time tracking of sunrise and sunset throughout the year, the position of the sun throughout the day, and the current moon phase, this watch face offers quick insights into daylight hours and nightfall. It also displays useful stats like the current weather, steps, heart rate, time, date, and remaining battery for your watch and your phone, all in a sleek, customizable interface. Whether you're planning activities, caring for outdoor animals, or navigating across seas or time zones, SolarSync helps you stay connected to the world around you and the natural cycles of day and night.


## How to Install

| Your watch | Get it from | Notes |
|---|---|---|
| **Wear OS 5 or newer, round** | [GitHub Releases](https://github.com/rhowell7/SolarSync-watch-faces/releases) (native version) | Free, with phone battery. Installs with `adb`, see below |
| **Older Wear OS, Tizen, others** | [Facer](#try-solarsync-purple-on-facer) | Easiest install |
| **Google Play** | Not yet | |

> **On Wear OS 6 or newer, the Facer versions are missing features.** Google's newer watch face format doesn't support Facer's sunrise/sunset, location, compass or phone battery data. Use the native version instead.

### Native Wear OS version

<img src="assets/wear-os-active.png" alt="SolarSync native on a Pixel Watch 2" width="300"/>

1. Download `solarsync.apk` from [Releases](https://github.com/rhowell7/SolarSync-watch-faces/releases).
2. Install [adb](https://developer.android.com/tools/releases/platform-tools) on your computer.
3. On the watch: **Settings > System > About > Versions**, tap **Build number** 7 times. Then in **Developer options**, turn on **Wireless debugging**.
4. Tap **Pair new device** and run `adb pair IP:PORT` with the address and code shown.
5. Run `adb connect IP:PORT` with the address on the main Wireless debugging screen (a different port), then `adb install solarsync.apk`.
6. Turn **Wireless debugging** off again.
7. Long-press your watch face, add **SolarSync**, then edit it to choose your **location** and **colors**.

**Phone battery:** install [Phone Battery Complication](https://github.com/amoledwatchfaces/Phone-Battery-Complication-Wear-OS) on your phone and watch, then choose it for the slot at the top.

**Battery:** the always-on (dimmed) screen shows only the time, date, batteries, sunrise and sunset, weather, steps and heart rate, with no rings or circles, so it lights much less of the screen.

**Good to know:** sunrise and sunset are calculated for the city you pick, so there's no GPS use, and the watch must be set to that city's time zone. Times are within about 2 minutes. The moon is drawn for the Northern Hemisphere. Dates are day-first for cities in Mexico and Europe. Don't see your city? [Add it](#adding-a-city) or [open an issue](https://github.com/rhowell7/SolarSync-watch-faces/issues).

**Cities (62):**
- **US:** Albuquerque, Anchorage, Atlanta, Austin, Boston, Charlotte, Chicago, Cleveland, Dallas, Denver, Detroit, Honolulu, Houston, Kansas City, Las Vegas, Los Angeles, Miami, Minneapolis, Nashville, New Orleans, New York, Okeechobee, Philadelphia, Phoenix, Pittsburgh, Portland, Salt Lake City, San Francisco, Seattle, Tampa, Washington DC
- **Canada:** Calgary, Edmonton, Halifax, Montréal, Ottawa, St. John's, Toronto, Winnipeg
- **Mexico:** Cancún, Guadalajara, Mérida, Mexico City, Monterrey, Tijuana
- **Europe:** Amsterdam, Athens, Barcelona, Berlin, Brussels, Copenhagen, Dublin, Düsseldorf, Lisbon, London, Madrid, Munich, Paris, Prague, Rome, Stockholm, Vienna

**Build it yourself:** you need Python 3 with Pillow, a JDK, and the Android SDK (build-tools 35.0.0 and platform android-35).

```
export ANDROID_HOME=~/Android/Sdk
python3 wear-os/build.py && python3 wear-os/test_faces.py
```

#### Adding a city

Add one line to the list in [`wear-os/cities.py`](wear-os/cities.py), in alphabetical order. Use the number in `NEXT_ID` as its ID, then raise `NEXT_ID` by one. The watch remembers a chosen city by its ID, so **never change or reuse one**. For example:

```python
    (63, 'Savannah', 'GA', 32.0809, -81.0912, -5, E_),
```

| Part | Example | What it is |
|---|---|---|
| ID | `63` | The current `NEXT_ID` |
| Name | `'Savannah'` | Shown on the face. Long names are shrunk to fit |
| Region | `'GA'` | State, province or country, shown when choosing a city. Add it to `DAY_FIRST` if dates there are written day first |
| Latitude | `32.0809` | Positive is north |
| Longitude | `-81.0912` | Positive is east, so cities in the Americas are **negative** |
| UTC offset | `-5` | Hours from UTC in **standard (winter) time**, even if the city has daylight saving: Eastern -5, Central -6, Mountain -7, Pacific -8 |
| Time zone | `E_` | `E_`, `C_`, `M_` or `P_` for Eastern, Central, Mountain or Pacific, or a full name like `'America/Phoenix'`. Only the tests use it |

To find the coordinates, right-click the city in Google Maps. Then rebuild and test, as above. The tests compare the sun times with NOAA's equations for every day of four years, and check the UTC offset against the time zone, the order, and the IDs. A watch face can have up to 100 cities. They can't tell whether the coordinates are for the right city, so double-check those.

Cities far enough north to have days without a sunrise or sunset aren't supported, and the moon is drawn for the Northern Hemisphere.

### Facer version

1. Download the [Facer](https://www.facer.io) app on your phone and watch.
2. Use the links below to sync your preferred **SolarSync** design to your device.
3. Enjoy real-time updates on your wellness and daily rhythms!


## Devices Supported

The Facer versions work on both round and square watch faces. The native Wear OS version is for round watches, and has been tested on a Pixel Watch 2.

![Round and Square Watch Face](assets/round-and-square.png)

---

## SolarSync-Purple Preview

| Active | Dim / Background |
|:---:|:---:|
| ![SolarSync Purple Active](assets/purple-active.png) | ![SolarSync Purple Dim](assets/purple-dim.png) |


## Try SolarSync-Purple on [Facer](https://www.facer.io/watchface/kyv3b40vy1):

<p align="center">
  <a href="https://www.facer.io/watchface/kyv3b40vy1">
    <img src="assets/purple-facer.png" alt="Try SolarSync-Purple on Facer" width="435" height="580"/>
  </a>
</p>

---

## SolarSync-PinkPurpleBlue Preview

| Active | Dim / Background |
|:---:|:---:|
| ![SolarSync PinkPurpleBlue Active](assets/pride-active.png) | ![SolarSync PinkPurpleBlue Dim](assets/pride-dim.png) |


## Try SolarSync-PinkPurpleBlue on [Facer](https://www.facer.io/watchface/WGaLd8kY6B):

<p align="center">
  <a href="https://www.facer.io/watchface/WGaLd8kY6B">
    <img src="assets/pride-facer.png" alt="Try SolarSync-PinkPurpleBlue on Facer" width="435" height="580"/>
  </a>
</p>

---

### Tags:

- Sunrise
- Sunset
- Moon phase
- Daylight tracking
- Heart rate
- Steps
- Weather
- Time
- Date
- Watch battery
- Phone battery
- Fitness
- Sun position
- Nature
- Solar cycle

---

## License

[MIT](LICENSE). Mods welcome!
