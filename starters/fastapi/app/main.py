import importlib
import pkgutil
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import config, db, routers
from app.llm import provider_name

FEATURES: list[str] = []


@asynccontextmanager
async def lifespan(_: FastAPI):
    db.init_db()
    yield


app = FastAPI(title="zero-to-demo", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)


def mount_every_router_module(app: FastAPI) -> None:
    for mod in sorted(pkgutil.iter_modules(routers.__path__), key=lambda m: m.name):
        module = importlib.import_module(f"app.routers.{mod.name}")
        if hasattr(module, "router"):
            app.include_router(module.router, prefix="/api")
            FEATURES.append(getattr(module, "FEATURE", mod.name))


mount_every_router_module(app)


@app.get("/api/health")
def health():
    return {"status": "ok", "backend": "fastapi", "llm_provider": provider_name(), "features": FEATURES}
