from http.client import HTTPException
from typing import List, Dict

from ninja import Router, Query

from asset_manager.schema import AssetOut, AssetFilterParams, AssetIn, \
    AssetPayloadCreate, AssetDeleteMultiple, AssetPayloadUpdate
from asset_manager.service import AssetService
from utils.response import StandardResponse, ExceptionResponse, Response, CreateResponse, NotFoundResponse

router = Router(tags=['Asset'])

@router.get('/', response={200: StandardResponse[List[AssetOut]], 500: ExceptionResponse[List[AssetOut]]})
def get_asset(request, params: Query[AssetFilterParams]):
    try:
        # Extract filter parameters
        buy_date_start = params.buy_date_start if params else None
        buy_date_end = params.buy_date_end if params else None

        # Call service with filter parameters
        result = AssetService.get_asset(
            buy_date_start=buy_date_start,
            buy_date_end=buy_date_end
        )

        print('result', result)
        response = StandardResponse(
            data=list(result),
            message="Assets retrieved successfully",
        )
        return Response(response)
    except Exception as e:
        print(e)
        response = ExceptionResponse()
        return Response(response)


@router.post('/', response={200: StandardResponse[AssetOut], 500: ExceptionResponse})
def create_asset(request, payload: AssetPayloadCreate):
    try:
        instance = AssetService.create(payload=payload)
        response = CreateResponse(
            data=instance,
            message="Create asset successful"
        )
        return Response(response)
    except Exception as e:
        print(e)
        return Response(ExceptionResponse(error=str(e)))


@router.put('/{asset_id}', response={200: StandardResponse[AssetOut], 404: ExceptionResponse, 500: ExceptionResponse})
def update_asset(request, asset_id: int, payload: AssetPayloadUpdate):
    try:
        instance = AssetService.update(asset_id=asset_id, payload=payload)
        response = StandardResponse(
            data=instance,
            message="Asset updated successfully"
        )
        return Response(response)
    except AssetService.model.DoesNotExist:
        return Response(NotFoundResponse(message=f"Asset with ID {asset_id} not found"))
    except Exception as e:
        print(e)
        return Response(ExceptionResponse(error=str(e)))


@router.delete('/delete-multiple', response={200: StandardResponse[Dict[str, int]], 500: ExceptionResponse})
def delete_multiple_assets(request, payload: AssetDeleteMultiple):
    try:
        deleted_count = AssetService.delete_multiple(ids=payload.ids)
        response = StandardResponse(
            data={"deleted_count": deleted_count},
            message=f"Successfully deleted {deleted_count} assets"
        )
        return Response(response)
    except Exception as e:
        print(e)
        return Response(ExceptionResponse(error=str(e)))


