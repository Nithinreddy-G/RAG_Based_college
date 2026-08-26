from datetime import datetime, timezone
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.auth import UserRegisterRequest, UserLoginRequest, TokenResponse, UserResponse, UpdateProfileRequest
from app.services.auth_service import auth_service

class AuthController:
    @staticmethod
    def register(request: UserRegisterRequest, db: Session) -> TokenResponse:
        clean_email = request.email.strip().lower()
        # Check existing email
        existing_user = db.query(User).filter(User.email == clean_email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="An account with this email already exists"
            )

        hashed_pwd = auth_service.get_password_hash(request.password.strip())
        role = request.role if request.role in ["student", "admin"] else "student"

        user = User(
            name=request.name.strip(),
            email=clean_email,
            passwordHash=hashed_pwd,
            role=role,
            createdAt=datetime.now(timezone.utc),
            lastLogin=datetime.now(timezone.utc)
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        token = auth_service.create_access_token(data={"sub": user.id, "email": user.email, "role": user.role})
        return TokenResponse(
            access_token=token,
            token_type="bearer",
            user=UserResponse.model_validate(user)
        )

    @staticmethod
    def login(request: UserLoginRequest, db: Session) -> TokenResponse:
        clean_email = request.email.strip().lower()
        clean_password = request.password.strip()

        user = db.query(User).filter(User.email == clean_email).first()
        if not user or not auth_service.verify_password(clean_password, user.passwordHash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password. Please try again.",
                headers={"WWW-Authenticate": "Bearer"}
            )

        user.lastLogin = datetime.now(timezone.utc)
        db.commit()
        db.refresh(user)

        token = auth_service.create_access_token(data={"sub": user.id, "email": user.email, "role": user.role})
        return TokenResponse(
            access_token=token,
            token_type="bearer",
            user=UserResponse.model_validate(user)
        )

    @staticmethod
    def get_me(current_user: User) -> UserResponse:
        return UserResponse.model_validate(current_user)

    @staticmethod
    def update_profile(current_user: User, req: UpdateProfileRequest, db: Session) -> UserResponse:
        if req.name:
            current_user.name = req.name.strip()
        if req.email and req.email.strip().lower() != current_user.email:
            clean_email = req.email.strip().lower()
            existing = db.query(User).filter(User.email == clean_email).first()
            if existing:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email is already taken")
            current_user.email = clean_email

        if req.newPassword:
            if not req.currentPassword or not auth_service.verify_password(req.currentPassword.strip(), current_user.passwordHash):
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Current password incorrect")
            current_user.passwordHash = auth_service.get_password_hash(req.newPassword.strip())

        db.commit()
        db.refresh(current_user)
        return UserResponse.model_validate(current_user)

auth_controller = AuthController()
