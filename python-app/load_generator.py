import os
import sys
import time
import logging
import requests
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

TIMEOUT_MARGIN = 10
log = logging.getLogger(__name__)

def require_env(name):
    value = os.environ.get(name)
    if value is None:
        sys.exit(f"Missing required environment variable: {name}")
    
    return value

@dataclass(frozen=True)
class Config:
    backend_url: str
    request_interval: float
    compute_duration: float
    concurrent_requests: int

    @classmethod
    def from_env(cls):
        return cls(
            backend_url=require_env("BACKEND_URL").rstrip("/"),
            request_interval=float(require_env("REQUEST_INTERVAL")),
            compute_duration=float(require_env("COMPUTE_DURATION")),
            concurrent_requests=int(require_env("CONCURRENT_REQUESTS")),
        )


class LoadGenerator:
    def __init__(self, config):
        self.config = config
        self.executor = ThreadPoolExecutor(max_workers=config.concurrent_requests)

    def run_forever(self):
        log.info("Started with %s", self.config)
        while True:
            self.send_batch()
            time.sleep(self.config.request_interval)

    def send_batch(self):
        requests_in_batch = range(self.config.concurrent_requests)
        list(self.executor.map(lambda _: self.send_request(), requests_in_batch))

    def send_request(self):
        url = f"{self.config.backend_url}/api/compute"
        try:
            response = requests.get(
                url,
                params={"seconds": self.config.compute_duration},
                timeout=self.config.compute_duration + TIMEOUT_MARGIN,
            )
            log.info("%s %s", response.status_code, response.text.strip())

        except requests.RequestException as error:
            log.error("Request to %s failed: %s", url, error)


def run():
    LoadGenerator(Config.from_env()).run_forever()
