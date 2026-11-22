# Open-Meteo current weather

Fetches the current weather for one location from [Open-Meteo](https://open-meteo.com/en/docs)
(free, no API key) and provides it as a compact one-line text, for example:

```
4,2C heiter  Wind NW 12km/h  Feuchte 75%
```

The controller fetches the data itself, so it works without any external server or script.
Labels are German and ASCII-only (no umlauts or degree sign), because the built-in matrix fonts
only contain characters 32..126.

## Output

* `/json/info` → `"u": {"Weather now": ["<text>"], "Weather status": ["OK, Stand 16:30"]}`
  (also visible on the Info page)
* Optionally the **name of a segment**. With the *Scrolling Text* effect on that segment the weather
  is shown directly on a matrix; long texts scroll automatically.

## Settings (Usermods page)

| Setting | Default | Description |
|---|---|---|
| `enabled` | `true` | |
| `latitude` / `longitude` | `0` | `0`/`0` uses the WLED location from *Time & Macros* |
| `refresh-minutes` | `10` | 5..1440; Open-Meteo updates current data every 15 minutes |
| `segment` | `-1` | segment ID whose name is set to the weather text, `-1` = off |

## Notes

* Uses plain HTTP (port 80) via AsyncTCP, which cannot do TLS. Open-Meteo serves the API over HTTP.
* Request pattern based on `usermod_v2_HttpPullLightControl`. Network callbacks only buffer data;
  parsing and segment updates happen in `loop()`.
* Failed requests are retried after one minute; the last good text is kept meanwhile.

## Build

```ini
[env:my_board]
extends = env:adafruit_matrixportal_esp32s3
custom_usermods = ${env:adafruit_matrixportal_esp32s3.custom_usermods} open_meteo_weather
```
