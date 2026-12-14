from typing import Annotated

import numpy as np
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, FiniteFloat

router = APIRouter(tags=['Statistics'])

Number = Annotated[FiniteFloat, Field(ge=-1e100, le=1e100)]

class Dataset(BaseModel):
    data: list[Number] = Field(min_length=1, max_length=100)

class StatisticsResponse(BaseModel):
    minimum: float
    maximum: float
    median: float
    mean: float
    std: float = Field(ge=0)

@router.post('/calculate/statistics', response_model=StatisticsResponse)
def calculate_statistics(dataset: Dataset):
    data = dataset.data
    if not np.isfinite(data).all():
        raise HTTPException(
            status_code=400,
            detail="Incompatible values"
        )
    
    return {
        'minimum': np.min(data),
        'maximum': np.max(data),
        'median': np.median(data),
        'mean': np.mean(data),
        'std': np.std(data)
    }
