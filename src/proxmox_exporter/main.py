import asyncio
import logging
from fastapi import FastAPI
import uvicorn

from proxmox_exporter.app_logging import configure_logger
from proxmox_exporter.metrics.views import router as metrics_router
from proxmox_exporter import BACKGROUND_REFRESH, HOST, PORT

log = logging.getLogger(__name__)
configure_logger()

api = FastAPI(
    title="Proxmox Exporter",
    root_path="/api/v1",
    docs_url="/swagger-ui",
    openapi_url="/docs/openapi.json",
    redoc_url="/docs",
)

server_config = uvicorn.Config(
    app=api,
    host=HOST,
    port=PORT,
    workers=1
)

@api.get("/health")
async def health():
    return {"status": "ok"}

api.include_router(metrics_router)

async def run_async():
    log.info(f"Starting Proxmox Exporter (with background refresh) on Address: [{HOST}], Port: [{PORT}]")
    
    server = uvicorn.Server(server_config)
    await server.serve()

def run():
    log.info(f"Starting Proxmox Exporter on Address: [{HOST}], Port: [{PORT}]")

    server = uvicorn.Server(server_config)
    server.serve()

def main():
    asyncio.run(run_async()) if BACKGROUND_REFRESH else run()

if __name__ == "__main__":
    main()