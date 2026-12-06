"""
locustfile.py - one virtual user hitting the practice target.

Run it:
    locust -f locustfile.py --host http://127.0.0.1:8000
Then open http://localhost:8089
"""
import logging

import gevent
from locust import HttpUser, between, events, task


WARMUP_SECONDS = 12
logger = logging.getLogger(__name__)


@events.init.add_listener
def configure_warmup(environment, **_kwargs):
    if not environment.parsed_options.headless:
        return

    def begin_measurement():
        environment.stats.reset_all()
        logger.info("Warm-up complete. Measurement started.")

    @environment.events.spawning_complete.add_listener
    def schedule_measurement(user_count, **_kwargs):
        gevent.spawn_later(WARMUP_SECONDS, begin_measurement)


class PracticeUser(HttpUser):
    # Think time: a real user pauses between actions. Without this, one
    # virtual user generates the load of about twenty real ones.
    wait_time = between(0.5, 1.5)

    @task(7)
    def list_items(self):
        # name= groups requests in the report. Without it, parameterised
        # URLs produce thousands of separate rows.
        self.client.get("/items", name="GET /items", timeout=5)

    @task(3)
    def view_item(self):
        self.client.get("/items/42", name="GET /items/[id]", timeout=5)
