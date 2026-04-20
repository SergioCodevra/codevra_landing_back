from app.demos.saas.features.auth.domain.schemas import LoginResponse, User
from app.infrastructure.security.jwt import create_access_token

# MOCK USERS
fake_users = {
    "admin@acme.demo": {
        "id": "1",
        "name": "Admin User",
        "role": "admin"
    },
    "user@acme.demo": {
        "id": "2",
        "name": "Regular User",
        "role": "member"
    }
}

class AuthService:

    @staticmethod
    def login(email: str) -> LoginResponse:
        user_data = fake_users.get(email)

        if not user_data:
            raise Exception("User not found")

        token = create_access_token({"sub": user_data["id"]})

        user = User(
            id=user_data["id"],
            email=email,
            name=user_data["name"],
            role=user_data["role"]
        )

        return LoginResponse(
            access_token=token,
            user=user
        )