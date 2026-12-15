import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from detector_utils import calculate_fps, count_detections


def test_calculate_fps():
    assert calculate_fps(0.0, 0.5) == 2.0
    assert calculate_fps(1.0, 1.0) == 0.0
    assert calculate_fps(2.0, 1.0) == 0.0


def test_count_detections():
    assert count_detections([]) == 0
    assert count_detections([SimpleNamespace(boxes=None)]) == 0
    assert count_detections([SimpleNamespace(boxes=[1, 2, 3])]) == 3
