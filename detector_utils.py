"""Pure helpers for phone_detector.py, kept importable without a camera or model."""


def calculate_fps(previous_time, current_time):
    """Frames per second between two timestamps; 0.0 for non-positive deltas."""
    delta = current_time - previous_time
    if delta <= 0:
        return 0.0
    return 1.0 / delta


def count_detections(results):
    """Number of detected boxes in the first Ultralytics result, 0 if none."""
    if not results:
        return 0
    boxes = getattr(results[0], "boxes", None)
    if boxes is None:
        return 0
    return len(boxes)
