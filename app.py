import time

import redis
from flask import Flask
import redis.exceptions
#dockerfile:- used to create the image of our code to docker image.
#docker-compose.yml:-Used to run multiple containers and they can interact with eachother.

app = Flask(__name__)
cache = redis.Redis(host='redis',port = 6379)


def get_hit_count():
    retries = 5
    while True:
        try:
            # cache.reset_retry_count()
            return cache.incr('hits')
        except redis.exceptions.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)

@app.route('/')
def hello():
    count = get_hit_count()
    return 'Hello Shishir! I have been seen {} times.\n'.format(count)
    