import json

import httpx

OPEN_SKY_URL = "https://opensky-network.org/api/states/all"

# A Seattle-area bounding box.
SEATTLE_BOUNDS = {
    "lamin": 47.35,   # southern latitude
    "lomin": -122.70, # western longitude
    "lamax": 47.85,   # northern latitude
    "lomax": -121.90, # eastern longitude
}

FIELD_NAMES = [
    "icao24",
    "callsign",
    "origin_country",
    "time_position",
    "last_contact",
    "longitude",
    "latitude",
    "baro_altitude",
    "on_ground",
    "velocity",
    "true_track",
    "vertical_rate",
    "sensors",
    "geo_altitude",
    "squawk",
    "spi",
    "position_source",
    "category",
]


def state_to_dict(state: list) -> dict:
    aircraft = {}

    for index, field_name in enumerate(FIELD_NAMES):
        if index < len(state):
            aircraft[field_name] = state[index]
        else:
            aircraft[field_name] = None

    return aircraft

def main() -> None:
    
    params = {
        **SEATTLE_BOUNDS,
        "extended": 1,
    }

    response = httpx.get(OPEN_SKY_URL, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    states = data.get("states") or []

    print(f"OpenSky timestamp: {data['time']}")
    print(f"Aircraft in Seattle-area bounds: {len(states)}")
    print()

    for state in states:
        aircraft = state_to_dict(state)
        print(json.dumps(aircraft, indent=2))
        print("-" * 60)


if __name__ == "__main__":
    main()