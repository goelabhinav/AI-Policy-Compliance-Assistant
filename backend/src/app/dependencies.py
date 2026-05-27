import uuid
from collections.abc import AsyncIterator

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AuthenticationError
from app.core.security import decode_token
from app.db.engine import create_session_factory
from app.db.models.user import User
from app.repositories.user_repo import UserRepository

security_scheme = HTTPBearer()


async def get_db_session(request: Request) -> AsyncIterator[AsyncSession]:
    """Get an async database session from the application's engine."""
    engine = request.app.state.db_engine
    session_factory = create_session_factory(engine)
    async with session_factory() as session:
        yield session


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    session: AsyncSession = Depends(get_db_session),
) -> User:
    """Extract and validate the current user from the JWT token."""
    token = credentials.credentials
    try:
        payload = decode_token(token)
    except JWTError:
        raise AuthenticationError(message="Invalid or expired token")

    if payload.get("type") != "access":
        raise AuthenticationError(message="Invalid token type")

    user_id_str = payload.get("sub")
    if not user_id_str:
        raise AuthenticationError(message="Invalid token payload")

    try:
        user_id = uuid.UUID(user_id_str)
    except ValueError:
        raise AuthenticationError(message="Invalid token payload")

    user_repo = UserRepository(session)
    user = await user_repo.get_by_id(user_id)
    if not user or not user.is_active:
        raise AuthenticationError(message="User not found or disabled")

    return user
