from datetime import UTC, datetime
from decimal import Decimal
from enum import IntEnum, StrEnum
from typing import NewType, TypeVar
from uuid import UUID

from django.db import models
import pydantic

import thelabdb.fields


class UppercaseChar(models.Model):
    value = thelabdb.fields.UppercaseCharField(max_length=25)


class NullChar(models.Model):
    value = thelabdb.fields.NullCharField(max_length=25)


class EncryptedText(models.Model):
    value = thelabdb.fields.EncryptedTextField()


class EncryptedChar(models.Model):
    value = thelabdb.fields.EncryptedCharField(max_length=25)


class EncryptedEmail(models.Model):
    value = thelabdb.fields.EncryptedEmailField()


class EncryptedInt(models.Model):
    value = thelabdb.fields.EncryptedIntegerField()


class EncryptedDate(models.Model):
    value = thelabdb.fields.EncryptedDateField()


class EncryptedDateTime(models.Model):
    value = thelabdb.fields.EncryptedDateTimeField()


class EncryptedNullable(models.Model):
    value = thelabdb.fields.EncryptedIntegerField(null=True)


StoreID = NewType("StoreID", int)
Rating = NewType("Rating", int)
ProductQty = NewType("ProductQty", int)

_StoreIDSet_contra = TypeVar(
    "_StoreIDSet_contra", contravariant=True, default=StoreID | None
)
_StoreIDGet_co = TypeVar("_StoreIDGet_co", covariant=True, default=StoreID)
_RatingSet_contra = TypeVar("_RatingSet_contra", contravariant=True, default=Rating)
_RatingGet_co = TypeVar("_RatingGet_co", covariant=True, default=Rating)
_ProductQtySet_contra = TypeVar(
    "_ProductQtySet_contra", contravariant=True, default=ProductQty
)
_ProductQtyGet_co = TypeVar("_ProductQtyGet_co", covariant=True, default=ProductQty)


class StoreIDAutoField(models.AutoField[_StoreIDSet_contra, _StoreIDGet_co]):
    _pyi_lookup_exact_type: StoreID


class RatingField(models.SmallIntegerField[_RatingSet_contra, _RatingGet_co]):
    _pyi_lookup_exact_type: Rating


class ProductQtyField(models.IntegerField[_ProductQtySet_contra, _ProductQtyGet_co]):
    _pyi_lookup_exact_type: ProductQty


class Store(models.Model):
    id = StoreIDAutoField(primary_key=True)
    rating = RatingField("Store Rating", null=True)


class Color(StrEnum):
    RED = "red"
    BLUE = "blue"


class Size(IntEnum):
    SM = 1
    MD = 2
    LG = 3


class ProductAttributes(pydantic.BaseModel):
    """Pydantic Model that stores a variety of different data types"""

    uuid: UUID
    online: bool
    in_store_locations: list[StoreID]
    price: Decimal
    color: Color
    size: Size
    first_available_dt: datetime = pydantic.Field(
        default_factory=lambda: datetime.now(tz=UTC)
    )
    discontinued_dt: datetime | None = None


class Product(models.Model):
    attrs = thelabdb.fields.PydanticField(ProductAttributes)


class Inventory(models.Model):
    store = models.ForeignKey(
        Store,
        related_name="inventory",
        on_delete=models.CASCADE,
    )
    product = models.ForeignKey(
        Product,
        related_name="inventory",
        on_delete=models.CASCADE,
    )
    qty_in_stock = ProductQtyField("Qty In Stock")
    qty_allocated = ProductQtyField("Qty Allocated")
