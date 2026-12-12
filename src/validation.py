
import pandas as pd
from pydantic import BaseModel, ValidationError, Field

class NetworkRecord(BaseModel):

    proto: str

    dur: float = Field(ge=0)

    sbytes: int = Field(ge=0)

    dbytes: int = Field(ge=0)

    label: int = Field(ge=0, le=1)


def validate_data(df):

    print("Starting validation...")

    required = [
        "proto", "dur", "sbytes",
        "dbytes", "label"
    ]

    missing = set(required) - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    # Validate a sample first
    sample = df[required].head(1000)

    valid_count = 0
    invalid_count = 0

    for record in sample.to_dict(orient="records"):

        try:
            NetworkRecord.model_validate(record)
            valid_count += 1

        except (ValidationError, ValueError, TypeError):
            invalid_count += 1

    print("Valid records:", valid_count)
    print("Invalid records:", invalid_count)

    return invalid_count == 0