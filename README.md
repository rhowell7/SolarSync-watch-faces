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

**Good to know:** sunrise and sunset are calculated for the US city you pick, so there's no GPS use, and the watch must be set to that city's time zone. Times are within about 2 minutes. The moon is drawn for the Northern Hemisphere. Don't see your city? Add a line to [`cities.py`](wear-os/cities.py) or open an issue.

**Cities:** Albuquerque, Anchorage, Atlanta, Austin, Boston, Charlotte, Chicago, Cleveland, Dallas, Denver, Detroit, Honolulu, Houston, Kansas City, Las Vegas, Los Angeles, Miami, Minneapolis, Nashville, New Orleans, New York, Okeechobee, Philadelphia, Phoenix, Pittsburgh, Portland, Salt Lake City, San Francisco, Seattle, Washington DC.

**Build it yourself:** you need Python 3 with Pillow, a JDK, and the Android SDK (build-tools 35.0.0 and platform android-35).

```
export ANDROID_HOME=~/Android/Sdk
python3 wear-os/build.py && python3 wear-os/test_faces.py
```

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
