from __future__ import annotations

import hashlib
import secrets


def hash_pin(pin: str, salt: str) -> str:
    token = f"{salt}:{pin}".encode("utf-8")
    return hashlib.sha256(token).hexdigest()


def new_token() -> str:
    return secrets.token_hex(16)


class AuthService:
    def __init__(self) -> None:
        self._users: dict[str, tuple[str, str]] = {}
        self._sessions: dict[str, str] = {}

    def register(self, username: str, pin: str) -> None:
        if username in self._users:
            raise ValueError("User already exists")
        salt = secrets.token_hex(8)
        self._users[username] = (salt, hash_pin(pin, salt))

    def login(self, username: str, pin: str) -> str:
        if username not in self._users:
            raise ValueError("Unknown user")
        salt, expected = self._users[username]
        if hash_pin(pin, salt) != expected:
            raise ValueError("Invalid credentials")
        session_token = new_token()
        self._sessions[session_token] = username
        return session_token

    def validate_token(self, session_token: str) -> bool:
        return session_token in self._sessions

    def logout(self, session_token: str) -> None:
        self._sessions.pop(session_token, None)
