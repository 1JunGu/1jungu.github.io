"""Resolve new talk cities for Jekyll without committing generated map files."""

from pathlib import Path

import frontmatter
import yaml
from geopy.extra.rate_limiter import RateLimiter
from geopy.geocoders import Nominatim


def main():
    cache = Path("_data/talk_locations.yml")
    coordinates = yaml.safe_load(cache.read_text(encoding="utf-8")) or {}
    cities = {
        talk["location"]
        for path in Path("_talks").glob("*.md")
        if (talk := frontmatter.load(path)).get("location")
    }
    missing = cities - coordinates.keys()
    if not missing:
        print(f"All {len(cities)} talk locations are available locally.")
        return

    geocoder = Nominatim(user_agent="1jungu.github.io/talkmap", timeout=10)
    lookup = RateLimiter(geocoder.geocode, min_delay_seconds=1.1, swallow_exceptions=False)
    for city in sorted(missing):
        point = lookup(city)
        if point is None:
            raise ValueError(f"Add coordinates for {city!r} to {cache}")
        coordinates[city] = [point.latitude, point.longitude]
        print(f"Resolved {city}: {coordinates[city]}")

    cache.write_text(yaml.safe_dump(coordinates, allow_unicode=True), encoding="utf-8")


if __name__ == "__main__":
    main()
