"""
Data downsampling utilities for time series data.

This module implements the LTTB (Largest Triangle Three Buckets) algorithm
for efficient downsampling of time series data while preserving visual characteristics.

Reference: https://github.com/sveinn-steinarsson/flot-downsample
"""

from typing import Any

import numpy as np
import pandas as pd

from .exceptions import DataAggregationException
from .validators import validate_target_points


def downsample_lttb(data: pd.DataFrame, target_points: int) -> pd.DataFrame:
    """
    Downsample time series data using the LTTB algorithm.

    The Largest Triangle Three Buckets (LTTB) algorithm preserves
    the visual characteristics of the data by selecting points that
    maintain the overall shape and trends.

    Args:
        data: DataFrame with 'timestamp' and 'value' columns
        target_points: Target number of points in downsampled data

    Returns:
        Downsampled DataFrame

    Raises:
        DataAggregationException: If downsampling fails
        ValidationException: If target_points is invalid
    """
    validate_target_points(target_points)

    if len(data) <= target_points:
        return data

    if "timestamp" not in data.columns or "value" not in data.columns:
        raise DataAggregationException(
            "DataFrame must contain 'timestamp' and 'value' columns",
            details={"columns": list(data.columns)},
        )

    try:
        # Sort by timestamp to ensure chronological order
        data = data.sort_values("timestamp").reset_index(drop=True)

        # Convert to numpy arrays for faster processing
        timestamps = pd.to_datetime(data["timestamp"]).astype(np.int64).values
        values = data["value"].astype(float).values

        # Always keep first and last points
        sampled_indices = [0]

        # Calculate bucket size
        bucket_size = (len(data) - 2) / (target_points - 2)

        # Initialize point_a as the first point
        point_a_idx = 0

        for i in range(target_points - 2):
            # Calculate average point of the next bucket
            avg_range_start = int((i + 1) * bucket_size) + 1
            avg_range_end = int((i + 2) * bucket_size) + 1
            avg_range_end = min(avg_range_end, len(data))

            avg_timestamp = np.mean(timestamps[avg_range_start:avg_range_end])
            avg_value = np.mean(values[avg_range_start:avg_range_end])

            # Calculate range for current bucket
            range_start = int(i * bucket_size) + 1
            range_end = int((i + 1) * bucket_size) + 1

            # Find point with largest triangle area
            point_a_time = timestamps[point_a_idx]
            point_a_val = values[point_a_idx]

            max_area = -1.0
            max_area_idx = range_start

            for idx in range(range_start, range_end):
                # Calculate triangle area
                area = abs(
                    (point_a_time - avg_timestamp) * (values[idx] - point_a_val)
                    - (point_a_time - timestamps[idx]) * (avg_value - point_a_val)
                )

                if area > max_area:
                    max_area = area
                    max_area_idx = idx

            sampled_indices.append(max_area_idx)
            point_a_idx = max_area_idx

        # Always keep last point
        sampled_indices.append(len(data) - 1)

        return data.iloc[sampled_indices].reset_index(drop=True)

    except Exception as e:
        raise DataAggregationException(
            f"LTTB downsampling failed: {str(e)}",
            details={"data_length": len(data), "target_points": target_points},
        ) from e


def aggregate_by_interval(
    data: pd.DataFrame, interval: str, agg_func: str = "mean"
) -> pd.DataFrame:
    """
    Aggregate time series data by time interval.

    Args:
        data: DataFrame with 'timestamp' and 'value' columns
        interval: Pandas time interval (e.g., '1min', '5min', '1h')
        agg_func: Aggregation function ('mean', 'max', 'min', 'median', 'sum')

    Returns:
        Aggregated DataFrame

    Raises:
        DataAggregationException: If aggregation fails
    """
    if "timestamp" not in data.columns or "value" not in data.columns:
        raise DataAggregationException(
            "DataFrame must contain 'timestamp' and 'value' columns",
            details={"columns": list(data.columns)},
        )

    valid_agg_funcs = {"mean", "max", "min", "median", "sum"}
    if agg_func not in valid_agg_funcs:
        raise DataAggregationException(
            f"Invalid aggregation function. Must be one of: {valid_agg_funcs}",
            details={"agg_func": agg_func},
        )

    try:
        # Ensure timestamp is datetime
        data = data.copy()
        data["timestamp"] = pd.to_datetime(data["timestamp"])

        # Set timestamp as index and resample
        data.set_index("timestamp", inplace=True)
        aggregated = data.resample(interval).agg(agg_func)

        # Reset index and drop NaN values
        aggregated = aggregated.reset_index().dropna()

        return aggregated

    except Exception as e:
        raise DataAggregationException(
            f"Interval aggregation failed: {str(e)}",
            details={"interval": interval, "agg_func": agg_func},
        ) from e


def calculate_statistics(data: pd.DataFrame) -> dict[str, Any]:
    """
    Calculate statistical metrics for time series data.

    Args:
        data: DataFrame with 'value' column

    Returns:
        Dictionary containing statistics

    Raises:
        DataAggregationException: If calculation fails
    """
    if "value" not in data.columns:
        raise DataAggregationException(
            "DataFrame must contain 'value' column", details={"columns": list(data.columns)}
        )

    try:
        values = data["value"].astype(float)

        return {
            "count": int(len(values)),
            "mean": float(values.mean()),
            "median": float(values.median()),
            "std": float(values.std()),
            "min": float(values.min()),
            "max": float(values.max()),
            "q25": float(values.quantile(0.25)),
            "q75": float(values.quantile(0.75)),
        }

    except Exception as e:
        raise DataAggregationException(f"Statistics calculation failed: {str(e)}") from e
