"""Match face-api.js descriptors against the reference photos for this session."""

import json
from math import dist

MAX_DISTANCE = 0.55
MIN_MARGIN = 0.05


def identify(descriptor, references):
    """Return the closest unambiguous name, or Unknown."""
    distances_by_name = {}
    for name, reference in references:
        distance = dist(descriptor, reference)
        distances_by_name[name] = min(distance, distances_by_name.get(name, float("inf")))

    ranked = sorted((distance, name) for name, distance in distances_by_name.items())
    if not ranked or ranked[0][0] > MAX_DISTANCE:
        return "Unknown"

    distance, name = ranked[0]
    if len(ranked) > 1 and ranked[1][0] - distance < MIN_MARGIN:
        return "Unknown"
    return name


def identify_frame(descriptors_json, references_json):
    """Accept JSON from JavaScript and return a label for each face in the frame."""
    references = json.loads(references_json)
    return json.dumps([identify(descriptor, references) for descriptor in json.loads(descriptors_json)])
