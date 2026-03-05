from sqlalchemy import Column
from sqlalchemy import Numeric
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from sqlalchemy import Integer

from app.models.base import Base


class Order(Base):

    __tablename__ = "orders"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"))

    order_external_id = Column(String)

    revenue = Column(Numeric)

    cost = Column(Numeric)

    profit = Column(Numeric)

    created_at = Column(DateTime, server_default=func.now())


class OrderItem(Base):

    __tablename__ = "order_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.id"))

    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"))

    quantity = Column(Integer)

    price = Column(Numeric)

    cost = Column(Numeric)