from datetime import datetime
from typing import Any, List, Optional, TypeVar, Generic, Tuple, TypedDict

from ninja import Schema, ModelSchema
from pydantic import BaseModel, Field, create_model

from asset.enums import StatusAsset, CategoryAsset
from asset_manager.models import AssetModel


class AssetIn(BaseModel):
    name: str
    status: StatusAsset


class AssetFilterParams(Schema):
    buy_date_start: Optional[datetime] = None
    buy_date_end: Optional[datetime] = None


class AssetOut(Schema):
    id: int
    name: str
    status: StatusAsset
    buy_date: datetime | None
    buy_price: float
    sell_date: datetime | None
    sell_price: float
    category: CategoryAsset
    expired_date: datetime | None
    reason: str | None
    note: str | None


class AssetPayloadCreate(BaseModel):
    name: str = Field(max_length=255)
    status: StatusAsset
    buy_date: datetime = Field(default=datetime.now())
    buy_price: float = 0
    sell_date: datetime | None = None
    sell_price: float = 0
    category: CategoryAsset
    expired_date: datetime | None = None
    reason: str | None = None
    note: str | None = None


class AssetPayloadUpdate(BaseModel):
    name: Optional[str] = Field(max_length=255, default=None)
    status: Optional[StatusAsset] = None
    buy_date: Optional[datetime] = None
    buy_price: Optional[float] = None
    sell_date: Optional[datetime] = None
    sell_price: Optional[float] = None
    category: Optional[CategoryAsset] = None
    expired_date: Optional[datetime] = None
    reason: Optional[str] = None
    note: Optional[str] = None


class AssetDeleteMultiple(Schema):
    ids: List[int] = Field(description="List of asset IDs to delete")
