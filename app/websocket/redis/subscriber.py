import json

from app.websocket.redis.client import (
    redis_client
)

async def redis_subscriber(
    manager
):

    pubsub = redis_client.pubsub()

    await pubsub.psubscribe("*")

    async for message in pubsub.listen():

        if message["type"] != "pmessage":
            continue

        channel = message["channel"]
        
        if isinstance(channel, bytes):
            channel = channel.decode("utf-8")

        data = json.loads(
            message["data"]
        )

        if channel.startswith("private:"):

            username = channel.split(":")[1]

            await manager.send_to_user(

                username,

                data
            )

        else:

            await manager.broadcast(

                channel,

                data
            )