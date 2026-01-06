"""
Parquet file handling utilities.

This module provides functions for reading and writing Parquet files
with proper error handling and validation.
"""

from pathlib import Path
from typing import Any, Optional

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

from .exceptions import ParquetReadException, ParquetWriteException
from .validators import validate_file_extension


def read_parquet_file(file_path: str | Path) -> pd.DataFrame:
    """
    Read a Parquet file and return a DataFrame.

    Args:
        file_path: Path to the Parquet file

    Returns:
        DataFrame containing the data

    Raises:
        ParquetReadException: If reading the file fails
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise ParquetReadException(
            f"File not found: {file_path}", details={"file_path": str(file_path)}
        )

    try:
        validate_file_extension(file_path.name, [".parquet"])
        df = pd.read_parquet(file_path)
        return df

    except ParquetReadException:
        raise
    except Exception as e:
        raise ParquetReadException(
            f"Failed to read Parquet file: {str(e)}", details={"file_path": str(file_path)}
        ) from e


def write_parquet_file(
    data: pd.DataFrame,
    file_path: str | Path,
    compression: str = "snappy",
    **kwargs: Any,
) -> None:
    """
    Write a DataFrame to a Parquet file.

    Args:
        data: DataFrame to write
        file_path: Path where the file will be written
        compression: Compression codec ('snappy', 'gzip', 'brotli', 'lz4', 'zstd')
        **kwargs: Additional arguments for pyarrow.parquet.write_table

    Raises:
        ParquetWriteException: If writing the file fails
    """
    file_path = Path(file_path)

    # Create parent directory if it doesn't exist
    file_path.parent.mkdir(parents=True, exist_ok=True)

    valid_compressions = {"snappy", "gzip", "brotli", "lz4", "zstd", "none"}
    if compression not in valid_compressions:
        raise ParquetWriteException(
            f"Invalid compression. Must be one of: {valid_compressions}",
            details={"compression": compression},
        )

    try:
        validate_file_extension(file_path.name, [".parquet"])

        # Convert DataFrame to PyArrow Table for better control
        table = pa.Table.from_pandas(data)

        # Write the Parquet file
        pq.write_table(table, file_path, compression=compression, **kwargs)

    except (ParquetWriteException, Exception) as e:
        if isinstance(e, ParquetWriteException):
            raise
        raise ParquetWriteException(
            f"Failed to write Parquet file: {str(e)}",
            details={"file_path": str(file_path), "compression": compression},
        ) from e


def get_parquet_metadata(file_path: str | Path) -> dict[str, Any]:
    """
    Read metadata from a Parquet file without loading the full data.

    Args:
        file_path: Path to the Parquet file

    Returns:
        Dictionary containing metadata

    Raises:
        ParquetReadException: If reading metadata fails
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise ParquetReadException(
            f"File not found: {file_path}", details={"file_path": str(file_path)}
        )

    try:
        parquet_file = pq.ParquetFile(file_path)
        metadata = parquet_file.metadata

        return {
            "num_rows": metadata.num_rows,
            "num_columns": metadata.num_columns,
            "num_row_groups": metadata.num_row_groups,
            "serialized_size": metadata.serialized_size,
            "schema": parquet_file.schema_arrow.to_string(),
            "columns": parquet_file.schema_arrow.names,
        }

    except Exception as e:
        raise ParquetReadException(
            f"Failed to read Parquet metadata: {str(e)}",
            details={"file_path": str(file_path)},
        ) from e


def write_parquet_bytes(
    data: pd.DataFrame, compression: str = "snappy"
) -> bytes:
    """
    Write a DataFrame to Parquet format and return as bytes.

    Useful for API responses where file needs to be sent without saving to disk.

    Args:
        data: DataFrame to write
        compression: Compression codec

    Returns:
        Parquet file content as bytes

    Raises:
        ParquetWriteException: If conversion fails
    """
    valid_compressions = {"snappy", "gzip", "brotli", "lz4", "zstd", "none"}
    if compression not in valid_compressions:
        raise ParquetWriteException(
            f"Invalid compression. Must be one of: {valid_compressions}",
            details={"compression": compression},
        )

    try:
        import io

        buffer = io.BytesIO()
        table = pa.Table.from_pandas(data)
        pq.write_table(table, buffer, compression=compression)
        return buffer.getvalue()

    except Exception as e:
        raise ParquetWriteException(
            f"Failed to write Parquet bytes: {str(e)}", details={"compression": compression}
        ) from e


def read_parquet_bytes(data: bytes) -> pd.DataFrame:
    """
    Read a Parquet file from bytes.

    Useful for reading uploaded files without saving to disk.

    Args:
        data: Parquet file content as bytes

    Returns:
        DataFrame containing the data

    Raises:
        ParquetReadException: If reading fails
    """
    try:
        import io

        buffer = io.BytesIO(data)
        table = pq.read_table(buffer)
        return table.to_pandas()

    except Exception as e:
        raise ParquetReadException(f"Failed to read Parquet bytes: {str(e)}") from e
