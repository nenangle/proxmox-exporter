import logging
from typing import List

from fastapi import APIRouter, Depends

from proxmox_exporter.metrics.model import Metrics

router = APIRouter()
logger = logging.getLogger(__name__)

async def get_cache():
    return "TEMP"

@router.get("/metrics", response_model=List[Metrics])
async def metrics(cache=Depends(get_cache)):
    return [Metrics()]