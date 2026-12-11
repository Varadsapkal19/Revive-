import sys
sys.path.insert(0, "backend")

from app.main import app
print("FastAPI app imported OK")
paths = [r.path for r in app.routes if hasattr(r, "path")]
print("Routes:", paths[:10])

from app.config import settings
print("ENVIRONMENT:", settings.ENVIRONMENT)
print("PORT:", settings.PORT)
print("DATABASE_URL:", settings.DATABASE_URL[:40] + "...")
print("REDIS_URL:", settings.REDIS_URL[:40] + "...")

from app.database import engine, Base
print("SQLAlchemy engine:", engine.url.drivername)
print("Tables:", list(Base.metadata.tables.keys())[:5])
