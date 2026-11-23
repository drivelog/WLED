# MQTT-Inventar

Diese Übersicht basiert auf dem MQTT-Snapshot vom 27. August 2026. Sie beschreibt die auf dem lokalen Broker beobachteten Geräte, Namensräume und besonders nutzbaren Messwerte.

## Broker und Payload-Formate

- Beobachteter Broker: `192.168.178.41:1883`
- Victron-Portal-ID: `c0619ab0909d`
- Victron-Livewerte haben üblicherweise das Format `{"value":...}`.
- Tasmota-Sensorwerte werden meist als verschachteltes JSON unter `tele/<gerät>/SENSOR` veröffentlicht.
- Jeisha/HeishaMon veröffentlicht überwiegend einzelne Klartext- oder Zahlenwerte.
- Shelly-Geräte verwenden je nach Generation einzelne Topics oder JSON-RPC-Ereignisse.

Bei Victron OS haben die Präfixe folgende Bedeutung:

| Präfix | Bedeutung | Beispiel |
|---|---|---|
| `N` | Benachrichtigung beziehungsweise aktueller Wert | `N/c0619ab0909d/system/0/Dc/Battery/Soc` |
| `R` | Wert oder Dienst aktiv abfragen | `R/c0619ab0909d/system/0/Serial` |
| `W` | Schreibzugriff auf eine Einstellung | `W/c0619ab0909d/settings/0/...` |

Ein Refresh aller Victron-Werte kann mit einer leeren Nachricht ausgelöst werden:

```text
Topic: R/c0619ab0909d/system/0/Serial
Payload: leer
```

## Empfohlene Displaywerte

| Anzeige | MQTT-Topic | Einheit |
|---|---|---:|
| Akku-Ladezustand | `N/c0619ab0909d/system/0/Dc/Battery/Soc` | `%` |
| Batteriestrom | `N/c0619ab0909d/system/0/Dc/Battery/Current` | `A` |
| Batterieleistung | `N/c0619ab0909d/system/0/Dc/Battery/Power` | `W` |
| Batteriespannung | `N/c0619ab0909d/system/0/Dc/Battery/Voltage` | `V` |
| Restlaufzeit | `N/c0619ab0909d/system/0/Dc/Battery/TimeToGo` | `s` |
| Netzleistung gesamt | `N/c0619ab0909d/grid/40/Ac/Power` | `W` |
| Hausverbrauch Phase 1 | `N/c0619ab0909d/system/0/Ac/Consumption/L1/Power` | `W` |
| PV Growatt | `N/c0619ab0909d/pvinverter/41/Ac/Power` | `W` |
| PV MPPT 0 | `N/c0619ab0909d/solarcharger/274/Pv/0/P` | `W` |
| PV MPPT 1 | `N/c0619ab0909d/solarcharger/274/Pv/1/P` | `W` |
| Außentemperatur | `tele/tasmota_esp32c3_heizung/SENSOR` → Sensor-ID `00000132F2CB` | `°C` |
| Warmwasser | `tele/warmwasser/SENSOR` → Sensor-ID `00000609DB72` | `°C` |
| Wärmepumpe Status | `jeisha/main/Heatpump_State` | `0/1` |
| Verdichter | `jeisha/main/Compressor_Freq` | `Hz` |
| WP-Verbrauch | `jeisha/main/Heat_Power_Consumption` | `W` |
| WP-Wärmeleistung | `jeisha/main/Heat_Power_Production` | `W` |
| Vorlauf | `jeisha/main/Main_Outlet_Temp` | `°C` |
| Rücklauf | `jeisha/main/Main_Inlet_Temp` | `°C` |
| Solltemperatur | `jeisha/main/Main_Target_Temp` | `°C` |
| Pumpenfluss | `jeisha/main/Pump_Flow` | `l/min` |
| Tür | `python/kueche/tuer` | Text |
| Riegel | `python/kueche/riegel` | Text |
| Garagenhelligkeit | `python/garage/dach/luxmeter` | `lx` |

## Victron-Systemübersicht

Basispfad:

```text
N/c0619ab0909d/system/0/
```

### AC-Netz und Verbrauch

Folgende Gruppen sind vorhanden:

- `Ac/Grid/L1`, `L2`, `L3`: Netzstrom und Netzleistung pro Phase
- `Ac/ActiveIn/L1`, `L2`, `L3`: aktiver AC-Eingang
- `Ac/Consumption/L1`, `L2`, `L3`: berechneter Verbrauch
- `Ac/ConsumptionOnInput/L1`, `L2`, `L3`: Lasten am Eingang
- `Ac/ConsumptionOnOutput/L1`, `L2`, `L3`: Lasten am Ausgang
- `Ac/PvOnGrid/L1`, `L2`, `L3`: PV auf Netzseite
- `Ac/PvOnOutput/L1`, `L2`, `L3`: PV auf Ausgangsseite
- `Ac/PvOnGenset/L1`, `L2`, `L3`: PV auf Generatorseite
- `Ac/Genset/L1`, `L2`, `L3`: Generatorwerte

Je Phase können insbesondere folgende Endpunkte vorhanden sein:

- `Power` in Watt
- `Current` in Ampere
- `Voltage` in Volt
- `Energy/Forward` und `Energy/Reverse` in kWh

Ein `null`-Wert bedeutet, dass das Topic existiert, aber aktuell keine entsprechende Quelle oder Messung aktiv ist.

### Batterie und DC-System

Basispfad:

```text
N/c0619ab0909d/system/0/Dc/
```

Verfügbare Gruppen und Werte:

- `Battery/Voltage`
- `Battery/Current`
- `Battery/Power`
- `Battery/Soc`
- `Battery/TimeToGo`
- `Battery/Capacity`
- `Battery/ConsumedAmphours`
- `Battery/State`
- `Battery/ChargeVoltage`
- `Battery/Temperature`
- `Battery/Alarms/*`
- `Vebus/Voltage`, `Current`, `Power`
- `System/Current`, `Power`, `MeasurementType`
- `InverterCharger/Current`, `Power`
- `Pv/Current`, `Power`
- `Alternator/Power`
- `FuelCell/Power`
- `Charger/Power`

### ESS, DVCC und Systemzustände

Beobachtete Gruppen:

- `Control/EssState`
- `Control/ActiveSocLimit`
- `Control/EffectiveChargeVoltage`
- `Control/Dvcc`
- `Control/ScheduledCharge`
- `Control/ScheduledChargeStatus`
- `SystemState/State`
- `SystemState/BatteryLife`
- `SystemState/LowSoc`
- `SystemState/ChargeDisabled`
- `SystemState/DischargeDisabled`
- `SystemState/UserChargeLimited`
- `SystemState/UserDischargeLimited`
- `DynamicEss/Available`
- `DynamicEss/Active`
- `DynamicEss/ErrorCode`
- `DynamicEss/TargetSoc`
- `DynamicEss/MinimumSoc`
- `DynamicEss/ChargeRate`
- `DynamicEss/WindowSoc`
- `LoadShedding/Available`
- `LoadShedding/Active`
- `LoadShedding/ErrorCode`

### Laufzeiten und Diagnosedaten

- `Timers/TimeOnGrid`
- `Timers/TimeOnInverter`
- `Timers/TimeOnGenerator`
- `Timers/TimeOff`
- `Devices/NumberOfVebusDevices`
- `Connected`
- `FirmwareVersion`
- `FirmwareBuild`
- `VebusService`
- `ActiveBatteryService`
- `ActiveBmsService`
- `ActiveBmsInstance`
- `Batteries`
- `AvailableBatteries`
- `AvailableBatteryServices`
- `AvailableBatteryMeasurements`

## Victron-Geräte

### Netzsensor EM24 – Instanz 40

Basispfad:

```text
N/c0619ab0909d/grid/40/
```

Verfügbar sind:

- `Ac/Power`: Gesamtleistung
- `Ac/Frequency`: Netzfrequenz
- `Ac/L1`, `L2`, `L3` mit `Power`, `Voltage`, `Current`
- `Ac/L1`, `L2`, `L3` mit `Energy/Forward`
- `Ac/Energy/Forward` und `Ac/Energy/Reverse`
- `Ac/PhaseSequence`
- `Connected`
- `NrOfPhases`
- `Role`
- `ProductName`, `CustomName`, `Serial`, `FirmwareVersion`, `HardwareVersion`

Vorzeichenkonvention laut Snapshot: Negative Netzleistung steht für Einspeisung, positive für Bezug.

### SmartShunt – Instanz 288

Basispfad:

```text
N/c0619ab0909d/battery/288/
```

Wichtige Werte:

- `Dc/0/Voltage`
- `Dc/0/Current`
- `Dc/0/Power`
- `Soc`
- `TimeToGo`
- `ConsumedAmphours`
- `Capacity`
- `History/*`
- `Alarms/Alarm`
- `Alarms/LowSoc`
- `Alarms/LowVoltage`, `HighVoltage`
- `Alarms/LowTemperature`, `HighTemperature`
- `Connected`, `ProductName`, `CustomName`, `FirmwareVersion`

### JK-BMS – Instanz 512

Basispfad:

```text
N/c0619ab0909d/battery/512/
```

Der Snapshot zeigt das JK-BMS als verfügbaren und aktiven BMS-Dienst. Typische vorhandene Werte sind:

- Spannung, Strom, Leistung und SOC
- Batterietemperatur
- Lade-/Entladegrenzen
- Zellspannungen und Alarmzustände, sofern vom BMS geliefert
- Produkt-, Firmware- und Verbindungsinformationen

### MultiPlus II – VE.Bus-Instanz 275

Basispfad:

```text
N/c0619ab0909d/vebus/275/
```

Beobachtete Kategorien:

- `Ac/ActiveIn/*`
- `Ac/Out/*`
- `Dc/0/*`
- `Energy/*`
- `Mode`
- `State`
- `VebusError`
- `Alarms/*`
- `Devices/*`
- `Hub/ChargeVoltage`
- `BatterySense/Voltage`, `Temperature`
- `ExtraBatteryCurrent`
- `PvInverter/Disable`
- Produkt-, Firmware- und Geräteinformationen

Ein im Snapshot ausdrücklich vorhandener Energiewert ist:

```text
N/c0619ab0909d/vebus/275/Energy/AcIn1ToInverter
```

### Solarregler – Instanzen 274 und 289

Basispfade:

```text
N/c0619ab0909d/solarcharger/274/
N/c0619ab0909d/solarcharger/289/
```

Aktuelle Werte:

- `Pv/0/P`, `V`, `I`
- bei Instanz 274 zusätzlich `Pv/1/P`, `V`, `I`
- `Dc/0/Voltage`, `Current`, `Power`
- `Yield/Power`
- `Yield/User`
- `Yield/System`
- `State`
- `Mode`
- `ErrorCode`
- `MppOperationMode`
- `Load/State`
- `Link/NetworkStatus`
- `Link/VoltageSense`
- `Link/ChargeVoltage`
- `Settings/ChargeCurrentLimit`
- `Settings/BatteryVoltageSetting`

Historienwerte unter `History/Daily/<Tag>/`:

- `Yield`
- `Consumption`
- `MaxPower`
- `MaxPvVoltage`
- `MaxBatteryVoltage`
- `MinBatteryVoltage`
- `MaxBatteryCurrent`
- `TimeInBulk`
- `TimeInAbsorption`
- `TimeInFloat`
- `LastError1` bis `LastError4`
- je Tracker `Pv/0..3/MaxPower`, `MaxVoltage`, `Yield`

### PV-Wechselrichter – Instanz 41

Basispfad:

```text
N/c0619ab0909d/pvinverter/41/
```

Für das Display wird aktuell verwendet:

```text
N/c0619ab0909d/pvinverter/41/Ac/Power
```

Je nach veröffentlichtem Dienst können außerdem AC-Leistung, Strom, Spannung, Frequenz, Energie und Phasenwerte vorhanden sein.

## Jeisha/HeishaMon-Wärmepumpe

Basispfad:

```text
jeisha/main/
```

### Betrieb und Leistung

- `Heatpump_State`
- `Operating_Mode_State`
- `Compressor_Freq`
- `Compressor_Current`
- `Heat_Power_Consumption`
- `Heat_Power_Production`
- `Cool_Power_Consumption`
- `Cool_Power_Production`
- `DHW_Power_Consumption`
- `DHW_Power_Production`
- `Pump_Flow`
- `Pump_Speed`
- `Pump_Duty`
- `Max_Pump_Duty`
- `Fan1_Motor_Speed`
- `Fan2_Motor_Speed`
- `Powerful_Mode_Time`
- `Quiet_Mode_Level`
- `Quiet_Mode_Schedule`

### Temperaturen

- `Main_Inlet_Temp`
- `Main_Outlet_Temp`
- `Main_Target_Temp`
- `Main_Hex_Outlet_Temp`
- `Outside_Temp`
- `Outside_Pipe_Temp`
- `Inside_Pipe_Temp`
- `DHW_Temp`
- `DHW_Target_Temp`
- `Buffer_Temp`
- `Solar_Temp`
- `Pool_Temp`
- `Room_Thermostat_Temp`
- `Z1_Temp`, `Z2_Temp`
- `Z1_Water_Temp`, `Z2_Water_Temp`
- `Z1_Water_Target_Temp`, `Z2_Water_Target_Temp`
- `Discharge_Temp`
- `Defrost_Temp`
- `Eva_Outlet_Temp`
- `Bypass_Outlet_Temp`
- `Ipm_Temp`
- `Second_Inlet_Temp`
- `Second_Room_Thermostat_Temp`
- `Economizer_Outlet_Temp`

Werte von `-78` oder `-128 °C` stehen bei HeishaMon üblicherweise für einen nicht vorhandenen beziehungsweise ungültigen Sensor und sollten nicht angezeigt werden.

### Zustände und Ventile

- `Force_DHW_State`
- `Main_Schedule_State`
- `Holiday_Mode_State`
- `Defrosting_State`
- `DHW_Heater_State`
- `Room_Heater_State`
- `Internal_Heater_State`
- `External_Heater_State`
- `Force_Heater_State`
- `Sterilization_State`
- `ThreeWay_Valve_State`
- `ThreeWay_Valve_State2`
- `TwoWay_Valve_State`
- `Z1_Pump_State`, `Z2_Pump_State`
- `Zones_State`
- `External_Control`
- `External_Heat_Cool_Control`
- `External_Compressor_Control`
- `External_Error_Signal`
- `Anti_Freeze_Mode`

### Heizkurven, Sollwerte und Konfiguration

- `DHW_Heat_Delta`, `Heat_Delta`, `Cool_Delta`
- `Heating_Mode`, `Cooling_Mode`
- `Heating_Off_Outdoor_Temp`, `Heater_On_Outdoor_Temp`
- `Heat_To_Cool_Temp`, `Cool_To_Heat_Temp`
- `Z1_Heat_Request_Temp`, `Z2_Heat_Request_Temp`
- `Z1_Cool_Request_Temp`, `Z2_Cool_Request_Temp`
- `Z1_Heat_Curve_*`, `Z2_Heat_Curve_*`
- `Z1_Cool_Curve_*`, `Z2_Cool_Curve_*`
- `Z1_Valve_PID`, `Z2_Valve_PID`
- `Buffer_Installed`, `Buffer_Tank_Delta`
- `DHW_Installed`
- `Solar_Mode`, `Solar_On_Delta`, `Solar_Off_Delta`
- `Solar_Frost_Protection`, `Solar_High_Limit`
- `Pump_Flowrate_Mode`
- `Liquid_Type`
- `Optional_PCB`
- `Alt_External_Sensor`
- `Z1_Sensor_Settings`, `Z2_Sensor_Settings`

### Betriebsstunden, Druck und Diagnose

- `Operations_Hours`
- `Operations_Counter`
- `Room_Heater_Operations_Hours`
- `DHW_Heater_Operations_Hours`
- `High_Pressure`
- `Low_Pressure`
- `Water_Pressure`
- `Error`
- `Heat_Pump_Model`
- `jeisha/stats`: Uptime, Spannung, freier Speicher, WLAN, MQTT-Reconnects, Lese- und CRC-Fehler
- `jeisha/LWT`: Online-/Offline-Status

## Tasmota

### Außentemperatur und Heizungsfühler

```text
tele/tasmota_esp32c3_heizung/SENSOR
```

Beobachtete DS18B20-Sensoren:

| Sensor-ID | Funktion laut bestehendem Python-Code |
|---|---|
| `00000132F2CB` | Außentemperatur |
| `002298430E82` | noch nicht benannt |
| `0201984302D2` | noch nicht benannt |
| `020198430001` | noch nicht benannt |
| `0023984304C5` | noch nicht benannt |

### Warmwasserfühler

```text
tele/warmwasser/SENSOR
```

| Sensor-ID | Funktion laut bestehendem Python-Code |
|---|---|
| `00000609DB72` | Warmwassertemperatur |
| `0310977965C2` | noch nicht benannt |
| `03109779AE9E` | noch nicht benannt |

### Stromzähler

```text
tele/stromzaehler/SENSOR
```

JSON-Pfade:

- `EFR24.Power_curr`: aktuelle Leistung in Watt
- `EFR24.Total_in`: Netzbezug gesamt in kWh
- `EFR24.Total_out`: Einspeisung gesamt in kWh

### Weitere beobachtete Tasmota-Geräte

- `garage`
- `radhaus`
- `carport`
- `hausnummer`
- `flurlampe`
- `Schlafzimmer`
- `briefkasten`
- `poolhauslichtaussen`
- `gartenwasser`
- `trinkwasseraussen`
- `solarthermie`

Übliche Topics:

- `tele/<gerät>/LWT`: Online/Offline
- `tele/<gerät>/STATE`: Zustand, Uptime, WLAN, Relais
- `tele/<gerät>/SENSOR`: Sensor- und Energiewerte
- `stat/<gerät>/POWER` beziehungsweise `POWER1..4`: bestätigter Schaltzustand
- `stat/<gerät>/RESULT`: Befehlsantwort als JSON
- `cmnd/<gerät>/POWER` beziehungsweise `POWER1..4`: Schaltbefehl

## Shelly

Beobachtete Namensräume:

- `shellies/shellyrgbw2-00BE68/white/0..3/*`
- `shellies/shellyrgbw2-EC64C9D1A478/white/0..3/*`
- `shellies/shelly1-68C63AFA0759/relay/0/*`
- `shellies/shellyix3-68C63AFA9A9B/input/0..2`
- `shellyplus2pm-a0dd6c4e44a4/events/rpc`
- `shellyplus2pm-a0dd6c4e1990/events/rpc`
- `shellyplusi4-78421c52a668/online`

Mögliche Werte:

- `on`/`off` beziehungsweise `ison`
- `power`
- `energy`
- `overpower`
- `brightness`
- `input`
- `command`
- `online`
- Gen2/Plus: JSON-RPC `NotifyStatus` mit `aenergy`, `ret_aenergy`, `by_minute` und `total`

## Eigene Python- und Status-Topics

Beobachtet wurden:

```text
python/cpLampDauer
python/szLampDauer
python/ZisternePumpAnDauer
python/sendinterval
python/kueche/tuer
python/kueche/riegel
python/garage/dach/luxmeter
```

Weitere Statusbereiche:

- `poolheizung/count/t_dach`
- `poolheizung/count/t_wasser`
- `poolheizung/count/fipu`
- `poolheizung/count/heiz`
- `poolheizung/count/live`
- `poolheizung/count/fipu_on`
- `poolheizung/count/heiz_on`
- `poolheizung/status/heiz`
- `poolheizung/status/fipu`

Diese Topics eignen sich besonders für Tür-, Riegel-, Garagen- und Anlagenstatus auf dem WLED-Display.

## Brokerstatistik

Unter `$SYS/broker/` stehen unter anderem zur Verfügung:

- Broker-Version und Uptime
- aktive und verbundene Clients
- Anzahl der Subscriptions
- gespeicherte und retained Nachrichten
- empfangene und gesendete Nachrichten
- empfangene und gesendete Bytes
- Lastwerte über 1, 5 und 15 Minuten
- Socket- und Verbindungsstatistiken

Diese Werte sind eher für Diagnose und Monitoring als für die normale Displayrotation geeignet.

## Abfragebeispiele

Alle Topics beobachten:

```powershell
mosquitto_sub -h 192.168.178.41 -p 1883 -t "#" -v
```

Nur Victron-Livewerte:

```powershell
mosquitto_sub -h 192.168.178.41 -p 1883 -t "N/c0619ab0909d/#" -v
```

Nur Wärmepumpe:

```powershell
mosquitto_sub -h 192.168.178.41 -p 1883 -t "jeisha/#" -v
```

Nur Tasmota-Telemetrie:

```powershell
mosquitto_sub -h 192.168.178.41 -p 1883 -t "tele/#" -v
```

Victron-Werte neu anfordern:

```powershell
mosquitto_pub -h 192.168.178.41 -p 1883 `
  -t "R/c0619ab0909d/system/0/Serial" `
  -n
```

## Hinweise zur Verarbeitung

- Victron-Werte immer aus dem JSON-Feld `value` lesen.
- `null` nicht als Null interpretieren, sondern als „kein Messwert vorhanden“.
- Bei Jeisha die ungültigen Temperaturwerte `-78` und `-128` ausfiltern.
- Für Warnungen zusätzlich Zeitstempel je Topic speichern und veraltete Werte kennzeichnen.
- Statuswerte wie Tür und Garage sollten die normale Seitenrotation priorisiert unterbrechen.
- Schreibende `W/...`- oder `cmnd/...`-Topics nur mit einer expliziten Freigabe verwenden.
