"""
Auto-generated middleware file
Contains middleware functions and groups defined in the collection
"""

import os
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable, List, Dict, Any
import jwt
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from textwrap import dedent


# Middleware: Auth Package Middleware
# Slug: auth_package_middleware
async def auth_package_middleware(request: Request) -> Dict[str, Any]:
    """
    Auth Package Middleware
    Generated from middleware ID: mid_acae04dea7404baf900a421a8cdce030
    """
    try:
        # Authorization:Bearer {{token}} = request.headers.get('Authorization')

        import logging
        import os
        import jwt
        from fastapi import HTTPException
        from sqlalchemy import text
        from database import SessionLocal

        # Configure logging
        logger = logging.getLogger(__name__)

        # Define public paths that don't require authentication
        public_paths = [
            "/mayson/auth/user/register",
            "/mayson/auth/user/login",
            "/docs",
            "/openapi.json",
            "/redoc",
            "/metrics",
            "/health",
            "/healthz",
            "/favicon.ico",
        ]

        # Get the request path
        request_path = request.url.path

        # Check if any public path is in the request path
        if any(public_path in request_path for public_path in public_paths):
            logger.debug(f"Skipping authentication for public path: {request_path}")
            return {}

        # Get configuration from environment variables
        auth_package_secret_key = dedent(
            """-----BEGIN PRIVATE KEY-----
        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
        nEpkDDsvnW1du3wgILMLYq0u/3Ol+xQ=
        -----END PRIVATE KEY-----
        """
        ).strip()
        auth_package_encryption = os.getenv("AUTH_P_ENCRYPTION", "HS256")
        auth_package_existing_db = (
            os.getenv("AUTH_P_EXISTING_DB", "true").lower() == "true"
        )
        auth_package_table_name = os.getenv("AUTH_P_TABLE_NAME", "mayson_platform_auth")
        auth_package_identity_key = os.getenv("AUTH_P_IDENTITY_KEY", "email")

        # Extract JWT token from Authorization header
        auth_header = request.headers.get("Authorization") or request.headers.get(
            "authorization"
        )

        if not auth_header:
            logger.warning(f"No Authorization header found for {request.url.path}")
            raise HTTPException(status_code=401, detail="Authorization header missing")

        # Extract token from "Bearer <token>" format
        token = None
        if auth_header.startswith("Bearer ") or auth_header.startswith("bearer "):
            token = auth_header[7:]
        else:
            token = auth_header

        try:
            # Decode and verify JWT token
            decoded_token = jwt.decode(
                token, auth_package_secret_key, algorithms=[auth_package_encryption]
            )

            logger.debug(
                f"JWT decoded successfully. Token contains: {list(decoded_token.keys())}"
            )

            # Extract user data from the 'data' field (as per your login service structure)
            if "data" not in decoded_token:
                raise HTTPException(
                    status_code=401,
                    detail="Invalid token structure: 'data' field not found",
                )

            user_data = decoded_token["data"]

            # Validate against database if enabled
            if auth_package_existing_db:
                if auth_package_identity_key not in user_data:
                    raise HTTPException(
                        status_code=401,
                        detail=f"Invalid token: required field '{auth_package_identity_key}' not found in token data",
                    )

                token_value = user_data[auth_package_identity_key]

                # Validate user exists in database
                db = SessionLocal()
                try:
                    query = text(
                        f"SELECT COUNT(*) FROM {auth_package_table_name} WHERE {auth_package_identity_key} = :value"
                    )
                    result = db.execute(query, {"value": token_value})
                    count = result.scalar()

                    if count == 0:
                        logger.warning(f"User {token_value} not found in database")
                        raise HTTPException(
                            status_code=401,
                            detail="Invalid token: user not found or inactive",
                        )

                    logger.debug(f"User {token_value} validated successfully")
                except Exception as e:
                    logger.error(f"Database validation error: {str(e)}")
                    raise HTTPException(
                        status_code=500,
                        detail="Error validating token against database",
                    )
                finally:
                    db.close()

            # Store decoded token in request state for use in route handlers
            request.state.decoded_token = decoded_token
            request.state.token_user_data = user_data
            request.state.token_user = user_data.get(auth_package_identity_key)

            logger.debug(
                f"Token validated successfully for user: {user_data.get(auth_package_identity_key)}"
            )

            return {"user_data": user_data, "decoded_token": decoded_token}

        except jwt.ExpiredSignatureError:
            logger.warning(f"JWT token has expired for {request.url.path}")
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError as e:
            logger.warning(f"Invalid JWT token for {request.url.path}: {str(e)}")
            raise HTTPException(status_code=401, detail="Invalid token")
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Token validation error: {str(e)}", exc_info=True)
            raise HTTPException(
                status_code=500, detail="Internal server error during authentication"
            )

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: CORS Middleware
# Slug: cors_middleware
async def cors_middleware(request: Request) -> Dict[str, Any]:
    """
    CORS Middleware
    Generated from middleware ID: mid_e37cec4d858c47289bc6324bd94a5aca
    """
    try:

        def setup_cors_middleware(app: FastAPI):
            """
            Setup CORS middleware with configuration from environment variables
            """

            # Get CORS configuration from environment variables
            origins = os.getenv("CORS_ORIGIN", "*").split(",")
            methods = os.getenv("CORS_METHOD", "GET,POST,PUT,DELETE,OPTIONS").split(",")
            allowed_headers = os.getenv("CORS_HEADERS", "*").split(",")
            exposed_headers = (
                os.getenv("CORS_EXPOSED_HEADERS", "").split(",")
                if os.getenv("CORS_EXPOSED_HEADERS")
                else []
            )
            credentials = os.getenv("CORS_CREDENTIALS", "false").lower() == "true"
            max_age = int(os.getenv("CORS_MAX_AGE", "3600"))

            # Add CORS middleware
            app.add_middleware(
                CORSMiddleware,
                allow_origins=origins,
                allow_credentials=credentials,
                allow_methods=methods,
                allow_headers=allowed_headers,
                expose_headers=exposed_headers,
                max_age=max_age,
            )

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware Group Dependency Functions


async def platform_auth_authentication_middleware_group_dependency(
    request: Request,
) -> Dict[str, Any]:
    """
    Dependency function for middleware group: platform_auth_authentication_middleware_group
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute auth_package_middleware
    middleware_result = await auth_package_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result


async def default_dependency(request: Request) -> Dict[str, Any]:
    """
    Dependency function for middleware group: default
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute cors_middleware
    middleware_result = await cors_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result
