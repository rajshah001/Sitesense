"""
Shared SlowAPI rate-limiter instance.

A single Limiter is created here and imported by both `main.py` (which registers
it on `app.state.limiter` and adds the `RateLimitExceeded` exception handler)
and the individual routers that decorate endpoints with `@limiter.limit(...)`.

Keeping the instance in this dedicated module avoids the circular import that
would occur if routers imported `limiter` from `main` (since `main` imports the
routers). This is the pattern recommended by the SlowAPI documentation.
"""

from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
