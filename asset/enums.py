from enum import Enum


class CategoryAsset(str, Enum):
    FOOD = 'FO0D'
    COSMETIC = 'COSMETICS'
    HOUSEHOLD = 'HOUSEHOLD'
    ELECTRONIC = 'ELECTRONICS'


class StatusAsset(str, Enum):
    USING = 'USING'
    USED = 'USED'
    LOSS = 'LOSS'
    BROKEN = 'BROKEN'
    NOT_USE = 'NOT_USE'
    GIVE = 'GIVE'