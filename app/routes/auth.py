# from typing import Annotated
#
# from fastapi import APIRouter, Depends
# from fastapi.security import OAuth2PasswordRequestForm
#
# from app.api.deps import CurrentUser, DBDep
# from app.schemas.user import Token, UserCreate, UserResponse
# from app.services.auth_service import auth_service
#
# router = APIRouter(prefix="/auth", tags=["Authentication"])
#
#
# @router.post(
#     "/register",
#     response_model=UserResponse,
#     status_code=201,
#     summary="Register a new user",
#     description="Create a new user account. Returns the created user profile.",
# )
# def register(payload: UserCreate, db: DBDep) -> UserResponse:
#     user = auth_service.register(db, payload)
#     return user  # type: ignore[return-value]
#
#
# @router.post(
#     "/login",
#     response_model=Token,
#     summary="Obtain a JWT access token",
#     description="Authenticate with email and password. Returns a Bearer token.",
# )
# def login(payload: UserCreate, db: DBDep) -> Token:
#     """JSON login endpoint — accepts ``{email, password}`` body."""
#     return auth_service.login(db, email=payload.email, password=payload.password)
#
#
# @router.post(
#     "/login/form",
#     response_model=Token,
#     include_in_schema=False,  # Internal — used by Swagger UI's Authorize button
# )
# def login_form(
#     form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
#     db: DBDep,
# ) -> Token:
#     """OAuth2 form-based login required by Swagger UI's Authorize flow."""
#     return auth_service.login(db, email=form_data.username, password=form_data.password)
#
#
# @router.get(
#     "/me",
#     response_model=UserResponse,
#     summary="Get current user profile",
#     description="Returns the profile of the currently authenticated user.",
# )
# def get_me(current_user: CurrentUser) -> UserResponse:
#     return current_user  # type: ignore[return-value]
