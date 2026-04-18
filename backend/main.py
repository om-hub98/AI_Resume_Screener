import logging
import sys

from fastapi import FastAPI
from api.routes import router

# Configure logging to display in console
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ],
    force=True
)

# Configure uvicorn and fastapi loggers
logging.getLogger("uvicorn").setLevel(logging.INFO)
logging.getLogger("uvicorn.access").setLevel(logging.INFO)
logging.getLogger("fastapi").setLevel(logging.INFO)

logger = logging.getLogger("resume_screener")

app = FastAPI()
app.include_router(router)

@app.on_event("startup")
async def startup_event():
    logger.info("Starting FastAPI backend")