from datetime import datetime
from typing import Optional

from asset_manager.models import AssetModel
from asset_manager.schema import AssetPayloadCreate, AssetPayloadUpdate


class AssetService:
    model = AssetModel

    @classmethod
    def get_asset(cls, buy_date_start: Optional[datetime] = None, buy_date_end: Optional[datetime] = None):
        queryset = cls.model.objects.all()

        if buy_date_start:
            queryset = queryset.filter(buy_date__gte=buy_date_start)

        if buy_date_end:
            queryset = queryset.filter(buy_date__lte=buy_date_end)

        return queryset


    @classmethod
    def create(cls, payload: AssetPayloadCreate):
        print(payload.model_dump())
        return cls.model.objects.create(**payload.model_dump())

    @classmethod
    def update(cls, asset_id: int, payload: AssetPayloadUpdate):
        """
        Update an asset by ID with the provided payload

        Args:
            asset_id: ID of the asset to update
            payload: Update payload with fields to update

        Returns:
            AssetModel: Updated asset instance
        """
        # Get the asset by ID
        asset = cls.model.objects.get(id=asset_id)

        # Update only the fields that are provided in the payload
        update_data = {k: v for k, v in payload.model_dump().items() if v is not None}

        # Apply updates to the asset
        for key, value in update_data.items():
            setattr(asset, key, value)

        # Save and return the updated asset
        asset.save()
        return asset

    @classmethod
    def delete_multiple(cls, ids: list[int]):
        """
        Delete multiple assets by their IDs

        Args:
            ids: List of asset IDs to delete

        Returns:
            int: Number of assets deleted
        """
        # Filter assets by IDs and delete them
        deleted_count, _ = cls.model.objects.filter(id__in=ids).delete()
        return deleted_count
