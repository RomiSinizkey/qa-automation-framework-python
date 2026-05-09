import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    """Project configuration loaded from environment variables.

    Interview note:
    Keeping URLs and credentials outside test logic makes the framework easier
    to run in local machines, CI, and different environments.
    """

    reqres_base_url: str = os.getenv("REQRES_BASE_URL", "https://reqres.in")
    reqres_api_key: str = os.getenv("REQRES_API_KEY", "reqres-free-v1")
    saucedemo_base_url: str = os.getenv("SAUCEDEMO_BASE_URL", "https://www.saucedemo.com")
    saucedemo_username: str = os.getenv("SAUCEDEMO_USERNAME", "standard_user")
    saucedemo_password: str = os.getenv("SAUCEDEMO_PASSWORD", "secret_sauce")
