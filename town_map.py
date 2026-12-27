"""TownMap: the graph of Bobon. Places are nodes and paths are two-way edges."""

import json


class TownMap:
    def __init__(self, areas, paths):
        self.areas = areas      # {"Barangays": ["San Juan", ...], ...}
        self.links = {place: [] for group in areas.values() for place in group}

        for place, nearby_places in paths.items():
            for nearby in nearby_places:
                self.link(place, nearby)

    @classmethod
    def from_file(cls, filename):
        with open(filename, encoding="utf-8") as file:
            data = json.load(file)
        return cls(data["areas"], data["paths"])

    @property
    def places(self):
        return list(self.links)

    def link(self, first, second):
        """Add a two-way path between two places."""
        if first not in self.links or second not in self.links:
            raise ValueError(f"Path uses a place not on the map: {first} - {second}")
        if second not in self.links[first]:
            self.links[first].append(second)
            self.links[second].append(first)

    def nearby(self, place):
        return self.links[place]

    def search(self, text):
        """Return every place that matches a number, a name, or part of a name."""
        text = text.strip().lower()
        if not text:
            return []
        if text.isdecimal():
            position = int(text)
            return [self.places[position - 1]] if 1 <= position <= len(self.places) else []

        exact = [place for place in self.places if place.lower() == text]
        return exact or [place for place in self.places if text in place.lower()]

    def is_valid(self, route):
        """Check that every step of a route follows a path on the map."""
        return all(b in self.links[a] for a, b in zip(route, route[1:]))
