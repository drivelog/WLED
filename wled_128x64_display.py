"""Large-font MQTT dashboard for a 128x64 WLED matrix.

The MQTT handling and sensor topics are shared with wled_80x20_display.py.
Time and date stay in a large fixed header. Two pages use twelve smaller,
non-overlapping data fields for energy and heating information.
"""

from __future__ import annotations

import argparse
import signal
import time
from typing import Any

import requests

import mqtt_source


DEFAULT_WLED_URL = "http://192.168.178.218/json/state"
DEFAULT_PAGE_SECONDS = 12
DEFAULT_BRIGHTNESS = 35
DEFAULT_NTP_SERVER = "0.wled.pool.ntp.org"

WHITE = (255, 255, 255)
BLUE = (80, 160, 255)
CYAN = (0, 190, 255)
GREEN = (0, 220, 80)
YELLOW = (255, 190, 0)
ORANGE = (255, 120, 0)
PURPLE = (180, 80, 255)
PINK = (255, 80, 120)
GRAY = (100, 100, 100)

DATA_ROW_STARTS = (16, 24, 32, 40, 48, 56)
DATA_ROW_STOPS = (24, 32, 40, 48, 56, 64)


def value_text(value: float | None, decimals: int = 0) -> str:
    if value is None:
        return "--"
    return f"{value:.{decimals}f}"


def source_value(values: Any, name: str) -> float | None:
    """Read optional fields without failing with an older mqtt_source.py."""
    return getattr(values, name, None)


def header_segment(
    segment_id: int,
    column: int,
    label: str,
    color: tuple[int, int, int],
) -> dict[str, Any]:
    """Create one large fixed header field for time or date."""
    start_x = 0 if column == 0 else 65
    return {
        "id": segment_id,
        "start": start_x,
        "stop": 64 if column == 0 else 128,
        "startY": 0,
        "stopY": 16,
        "fx": 122,
        "n": label[:32],
        "sx": 200,
        "ix": 128,
        "c1": 0,
        "c2": 128,
        "pal": 0,
        "col": [list(color), [0, 0, 0], [0, 0, 0]],
    }


def data_segment(
    segment_id: int,
    column: int,
    row: int,
    label: str,
    color: tuple[int, int, int],
) -> dict[str, Any]:
    """Create one fixed small data field below the header."""
    start_x = 0 if column == 0 else 65
    start_y = DATA_ROW_STARTS[row]
    return {
        "id": segment_id,
        "start": start_x,
        "stop": 64 if column == 0 else 128,
        "startY": start_y,
        "stopY": DATA_ROW_STOPS[row],
        "fx": 122,
        "n": label[:32],
        "sx": 215,
        "ix": 128,
        "c1": 0,
        "c2": 64,
        "pal": 0,
        "col": [list(color), [0, 0, 0], [0, 0, 0]],
    }


def line_segment(
    segment_id: int,
    start_x: int,
    stop_x: int,
    start_y: int,
    stop_y: int,
) -> dict[str, Any]:
    return {
        "id": segment_id,
        "start": start_x,
        "stop": stop_x,
        "startY": start_y,
        "stopY": stop_y,
        "fx": 0,
        "pal": 0,
        "col": [[24, 24, 24], [0, 0, 0], [0, 0, 0]],
    }


def configure_wled_time(wled_state_url: str) -> None:
    """Configure WLED for Berlin time with automatic CET/CEST switching."""
    config_url = wled_state_url.rsplit("/", 1)[0] + "/cfg"
    response = requests.post(
        config_url,
        json={
            "if": {
                "ntp": {
                    "en": True,
                    "host": DEFAULT_NTP_SERVER,
                    "tz": 2,
                    "offset": 0,
                    "ampm": False,
                }
            }
        },
        timeout=5,
    )
    response.raise_for_status()

    # Supply an immediate UTC fallback while WLED waits for its first NTP reply.
    response = requests.post(
        wled_state_url,
        json={"time": int(time.time())},
        timeout=5,
    )
    response.raise_for_status()


def dashboard_pages() -> list[list[tuple[str, tuple[int, int, int]]]]:
    """Build separate energy and heating pages without repeated data fields."""
    with mqtt_source.values_lock:
        values = mqtt_source.values
        pv_power = values.pv_growatt + values.pv_mppt_0 + values.pv_mppt_1
        battery_color = GREEN if (values.battery_current or 0) >= 0 else (255, 60, 0)
        grid_color = GREEN if (values.grid_power or 0) < 0 else (255, 170, 0)
        wp_state = "EIN" if values.heat_pump_on else "AUS" if values.heat_pump_on is not None else "--"
        pv_state = "PV EIN" if pv_power > 20 else "PV AUS"
        grid_state = "EINSP" if (values.grid_power or 0) < 0 else "BEZUG"
        battery_state = "LADEN" if (values.battery_current or 0) > 0.2 else "ENTL" if (values.battery_current or 0) < -0.2 else "RUHE"

        return [
            [
                (f"PV {value_text(pv_power)} W", YELLOW),
                (f"NETZ {value_text(values.grid_power)} W", grid_color),
                (f"AKKU {value_text(values.battery_soc)} %", battery_color),
                (f"BAT {value_text(values.battery_current, 1)} A", battery_color),
                (f"PV1 {value_text(values.pv_growatt)} W", YELLOW),
                (f"PV2 {value_text(values.pv_mppt_0)} W", YELLOW),
                (f"PV3 {value_text(values.pv_mppt_1)} W", YELLOW),
                (f"HAUS {value_text(source_value(values, 'house_power'))} W", CYAN),
                (pv_state, YELLOW),
                (grid_state, grid_color),
                (battery_state, battery_color),
                ("ENERGIE", GREEN),
            ],
            [
                (f"WP {wp_state}", PURPLE if wp_state == "EIN" else GRAY),
                (f"WP {value_text(values.heat_pump_power)} W", PURPLE),
                (f"COMP {value_text(source_value(values, 'heat_pump_frequency'))} Hz", PURPLE),
                (f"VORL {value_text(values.heat_pump_outlet, 1)} C", PINK),
                (f"RUECK {value_text(source_value(values, 'heat_pump_inlet'), 1)} C", CYAN),
                (f"SOLL {value_text(source_value(values, 'heat_pump_target'), 1)} C", WHITE),
                (f"FLOW {value_text(source_value(values, 'heat_pump_flow'), 1)} L", CYAN),
                (f"HEAT {value_text(source_value(values, 'heat_pump_production'))} W", PINK),
                (f"BWW {value_text(values.hot_water_power)} W", ORANGE),
                (f"AUSS {value_text(values.outside_temperature, 1)} C", CYAN),
                (f"WW {value_text(values.hot_water_temperature, 1)} C", ORANGE),
                ("WAERME", PINK),
            ],
        ]


def send_page(
    wled_url: str,
    cells: list[tuple[str, tuple[int, int, int]]],
    brightness: int,
) -> None:
    segments = [
        header_segment(0, 0, "#TIME0", WHITE),
        header_segment(1, 1, "#DATE0", BLUE),
    ]
    segments.extend(
        data_segment(index + 2, index % 2, index // 2, label, color)
        for index, (label, color) in enumerate(cells)
    )
    segments.extend(
        [
            line_segment(20, 64, 65, 0, 64),
            {"id": 14, "stop": 0},
            {"id": 15, "stop": 0},
            {"id": 16, "stop": 0},
            {"id": 17, "stop": 0},
            {"id": 18, "stop": 0},
            {"id": 19, "stop": 0},
        ]
    )
    response = requests.post(
        wled_url,
        json={
            "on": True,
            "bri": brightness,
            "transition": 0,
            "mainseg": 0,
            "seg": segments,
        },
        timeout=5,
    )
    response.raise_for_status()


def arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="128x64 WLED MQTT dashboard")
    parser.add_argument("--wled-url", default=DEFAULT_WLED_URL)
    parser.add_argument("--page-seconds", type=int, default=DEFAULT_PAGE_SECONDS)
    parser.add_argument("--brightness", type=int, choices=range(1, 256), default=DEFAULT_BRIGHTNESS)
    return parser.parse_args()


def main() -> None:
    args = arguments()
    signal.signal(signal.SIGINT, mqtt_source.stop)
    signal.signal(signal.SIGTERM, mqtt_source.stop)
    configure_wled_time(args.wled_url)
    clients = mqtt_source.connect_clients()
    print(f"WLED time configured for Europe/Berlin (CET/CEST) via {DEFAULT_NTP_SERVER}")
    print(f"128x64 dashboard started on {args.wled_url}; stop with Ctrl+C")

    try:
        while not mqtt_source.stop_event.is_set():
            for page in dashboard_pages():
                if mqtt_source.stop_event.is_set():
                    break
                try:
                    send_page(args.wled_url, page, args.brightness)
                except requests.RequestException as error:
                    print(f"WLED request failed: {error}")
                mqtt_source.stop_event.wait(max(2, args.page_seconds))
    finally:
        for client in clients:
            client.loop_stop()
            client.disconnect()


if __name__ == "__main__":
    main()
