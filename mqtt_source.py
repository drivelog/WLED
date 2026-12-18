"""Shared MQTT data source for the WLED information displays."""

from __future__ import annotations

import json
import threading
from dataclasses import dataclass
from typing import Any

import paho.mqtt.client as mqtt


HOUSE_MQTT_HOST = "192.168.178.41"
VENUS_MQTT_HOST = "192.168.178.57"
MQTT_PORT = 1883
VENUS_PORTAL_ID = "c0619ab0909d"


@dataclass
class DisplayValues:
    """Latest values received from the house and Victron MQTT brokers."""

    outside_temperature: float | None = None
    hot_water_temperature: float | None = None
    hot_water_power: float | None = None
    heat_pump_on: bool | None = None
    heat_pump_frequency: float | None = None
    heat_pump_power: float | None = None
    heat_pump_production: float | None = None
    heat_pump_flow: float | None = None
    heat_pump_inlet: float | None = None
    heat_pump_outlet: float | None = None
    heat_pump_target: float | None = None
    battery_soc: float | None = None
    battery_current: float | None = None
    grid_power: float | None = None
    house_power: float | None = None
    pv_growatt: float = 0.0
    pv_mppt_0: float = 0.0
    pv_mppt_1: float = 0.0


values = DisplayValues()
values_lock = threading.Lock()
stop_event = threading.Event()


def create_client(client_id: str) -> mqtt.Client:
    """Create a client compatible with paho-mqtt 1.x and 2.x."""
    try:
        return mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, client_id=client_id)
    except AttributeError:
        return mqtt.Client(client_id=client_id)


def json_value(payload: bytes) -> float | None:
    """Read the numeric value from a Victron {\"value\": ...} payload."""
    try:
        value = json.loads(payload.decode("utf-8")).get("value")
        return None if value is None else float(value)
    except (UnicodeDecodeError, ValueError, TypeError, AttributeError):
        return None


def plain_number(payload: bytes) -> float | None:
    try:
        return float(payload.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return None


def on_venus_message(client: mqtt.Client, userdata: Any, message: mqtt.MQTTMessage) -> None:
    received = json_value(message.payload)
    if received is None:
        return

    with values_lock:
        if message.topic.endswith("/Dc/Battery/Soc"):
            values.battery_soc = received
        elif message.topic.endswith("/Dc/Battery/Current"):
            values.battery_current = received
        elif message.topic.endswith("/grid/40/Ac/Power"):
            values.grid_power = received
        elif message.topic.endswith("/system/0/Ac/Consumption/L1/Power"):
            values.house_power = received
        elif message.topic.endswith("/pvinverter/41/Ac/Power"):
            values.pv_growatt = received
        elif message.topic.endswith("/solarcharger/274/Pv/0/P"):
            values.pv_mppt_0 = received
        elif message.topic.endswith("/solarcharger/274/Pv/1/P"):
            values.pv_mppt_1 = received


def update_temperature_sensors(payload: bytes) -> None:
    try:
        data = json.loads(payload.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return

    with values_lock:
        for sensor in data.values():
            if not isinstance(sensor, dict):
                continue
            sensor_id = str(sensor.get("Id", "")).upper()
            temperature = sensor.get("Temperature")
            if temperature is None:
                continue
            try:
                received = float(temperature)
            except (TypeError, ValueError):
                continue
            if sensor_id == "00000132F2CB":
                values.outside_temperature = received
            elif sensor_id == "00000609DB72":
                values.hot_water_temperature = received


def on_house_message(client: mqtt.Client, userdata: Any, message: mqtt.MQTTMessage) -> None:
    if message.topic in ("tele/warmwasser/SENSOR", "tele/tasmota_esp32c3_heizung/SENSOR"):
        update_temperature_sensors(message.payload)
        return

    with values_lock:
        if message.topic == "jeisha/main/Heatpump_State":
            received = plain_number(message.payload)
            if received is not None:
                values.heat_pump_on = received != 0
        elif message.topic == "jeisha/main/Compressor_Freq":
            values.heat_pump_frequency = plain_number(message.payload)
        elif message.topic == "jeisha/main/Heat_Power_Consumption":
            values.heat_pump_power = plain_number(message.payload)
        elif message.topic == "jeisha/main/Heat_Power_Production":
            values.heat_pump_production = plain_number(message.payload)
        elif message.topic == "jeisha/main/Pump_Flow":
            values.heat_pump_flow = plain_number(message.payload)
        elif message.topic == "jeisha/main/Main_Inlet_Temp":
            values.heat_pump_inlet = plain_number(message.payload)
        elif message.topic == "jeisha/main/Main_Outlet_Temp":
            values.heat_pump_outlet = plain_number(message.payload)
        elif message.topic == "jeisha/main/Main_Target_Temp":
            values.heat_pump_target = plain_number(message.payload)
        elif message.topic == "tele/brauchwasser_wp/SENSOR":
            try:
                data = json.loads(message.payload.decode("utf-8"))
                power = data.get("ENERGY", {}).get("Power")
                values.hot_water_power = None if power is None else float(power)
            except (UnicodeDecodeError, json.JSONDecodeError, TypeError, ValueError):
                pass


HOUSE_TOPICS = (
    "tele/warmwasser/SENSOR",
    "tele/tasmota_esp32c3_heizung/SENSOR",
    "tele/brauchwasser_wp/SENSOR",
    "jeisha/main/Heatpump_State",
    "jeisha/main/Compressor_Freq",
    "jeisha/main/Heat_Power_Consumption",
    "jeisha/main/Heat_Power_Production",
    "jeisha/main/Pump_Flow",
    "jeisha/main/Main_Inlet_Temp",
    "jeisha/main/Main_Outlet_Temp",
    "jeisha/main/Main_Target_Temp",
)

VENUS_TOPICS = (
    f"N/{VENUS_PORTAL_ID}/system/0/Dc/Battery/Soc",
    f"N/{VENUS_PORTAL_ID}/system/0/Dc/Battery/Current",
    f"N/{VENUS_PORTAL_ID}/grid/40/Ac/Power",
    f"N/{VENUS_PORTAL_ID}/system/0/Ac/Consumption/L1/Power",
    f"N/{VENUS_PORTAL_ID}/pvinverter/41/Ac/Power",
    f"N/{VENUS_PORTAL_ID}/solarcharger/274/Pv/0/P",
    f"N/{VENUS_PORTAL_ID}/solarcharger/274/Pv/1/P",
)


def connect_clients(client_prefix: str = "wled-display") -> list[mqtt.Client]:
    """Connect both brokers, subscribe all topics, and start network loops.

    Each running dashboard needs its own client_prefix: a broker disconnects
    an existing client when another one connects with the same client ID.
    """
    # AI: below section was generated by an AI
    house = create_client(f"{client_prefix}-house")
    # AI: end
    house.on_message = on_house_message
    house.connect(HOUSE_MQTT_HOST, MQTT_PORT, 60)
    for topic in HOUSE_TOPICS:
        house.subscribe(topic)
    house.loop_start()

    venus = create_client(f"{client_prefix}-venus")
    venus.on_message = on_venus_message
    venus.connect(VENUS_MQTT_HOST, MQTT_PORT, 60)
    for topic in VENUS_TOPICS:
        venus.subscribe(topic)
    venus.loop_start()

    # Request every displayed value after subscribing. Some Venus MQTT values
    # are only published after a change, so subscribing alone can retain an
    # outdated battery state of charge indefinitely.
    for topic in VENUS_TOPICS:
        venus.publish(f"R/{topic[2:]}", "")
    return [house, venus]


def stop(signum: int, frame: Any) -> None:
    stop_event.set()
