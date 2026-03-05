from jose import jwt
from datetime import datetime
from datetime import timedelta

from app.core.config import settings


def create_token(user_id, tenant_id):

    payload = {
        "user_id": str(user_id),
        "tenant_id": str(tenant_id),
        "exp": datetime.utcnow() + timedelta(hours=settings.ACCESS_TOKEN_EXPIRE_HOURS)
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET,
        algorithm=settings.JWT_ALGORITHM
    )

    return token