import pandas as pd

from tcis.advanced.scoring import compute_congestion_score, label_severity


def test_congestion_score_is_bounded():
    data = pd.DataFrame(
        {
            "traffic_volume": [5000],
            "road_capacity": [1000],
            "avg_speed_kmph": [0],
            "accident_count": [10],
        }
    )
    score = compute_congestion_score(data).iloc[0]
    assert score == 100
    assert label_severity(score) == "Severe"

