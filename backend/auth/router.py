"""
Auth router — login, register, user management.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database import get_db, User
from backend.models.schemas import TokenRequest, TokenResponse, UserCreate, UserResponse
from backend.auth.dependencies import (
    verify_password, get_password_hash, create_access_token, require_role
)

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
async def login(form: TokenRequest, db: AsyncSession = Depends(get_db)):
    """Authenticate and return JWT token."""
    result = await db.execute(select(User).where(User.username == form.username))
    user = result.scalar_one_or_none()

    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    token = create_access_token(data={"sub": user.username, "role": user.role})
    return TokenResponse(
        access_token=token,
        role=user.role,
        bank_id=user.bank_id,
    )


@router.post("/register", response_model=UserResponse, status_code=201)
async def register(form: UserCreate, db: AsyncSession = Depends(get_db)):
    """Register a new user."""
    # Check if username exists
    result = await db.execute(select(User).where(User.username == form.username))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Username already exists")

    user = User(
        username=form.username,
        hashed_password=get_password_hash(form.password),
        role=form.role,
        bank_id=form.bank_id,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    return UserResponse(
        id=user.id,
        username=user.username,
        role=user.role,
        bank_id=user.bank_id,
        is_active=user.is_active,
    )


@router.get("/users", response_model=list[UserResponse])
async def list_users(
    _user=Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Admin-only: list all users."""
    result = await db.execute(select(User))
    users = result.scalars().all()
    return [
        UserResponse(
            id=u.id, username=u.username, role=u.role,
            bank_id=u.bank_id, is_active=u.is_active,
        )
        for u in users
    ]
