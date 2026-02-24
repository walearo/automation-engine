"""
Queue Configuration

Provides a central Redis-backed job queue similar to BullMQ.
"""

import redis
from rq import Queue

from libs.logging.logger import get_logger

logger = get_logger("queue")

# Redis connection (docker service name)
redis_conn = redis.Redis(host="localhost", port=6379)

# Named queue (equivalent to Bull queue name)
document_queue = Queue("document-processing", connection=redis_conn)

logger.info("Queue initialised: document-processing")