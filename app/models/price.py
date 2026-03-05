from sqlalchemy import Column
from sqlalchemy import Numeric
from sqlalchemy import ForeignKey
from sqlalchemy import Date
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.models.base import Base


class ProductPrice(Base):

    __tablename__ = "product_prices"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"))

    cost = Column(Numeric)

    price = Column(Numeric)

    effective_date = Column(Date)