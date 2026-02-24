"""
Queue Worker

Runs continuously and executes jobs from Redis queue.
Equivalent to a BullMQ worker service.
"""

import redis
from rq import Worker, Queue, Connection

from libs.logging.logger import get_logger

logger = get_logger("rq-worker")

listen = ["document-processing"]

redis_conn = redis.Redis(host="localhost", port=6379)

if __name__ == "__main__":
    logger.info("Starting RQ worker...")
    with Connection(redis_conn):
        worker = Worker(map(Queue, listen))
        worker.work()