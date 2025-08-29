from ninja import NinjaAPI

api = NinjaAPI()

api.add_router('/asset', 'asset_manager.api.router')