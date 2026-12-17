"""발행/구독. MQTT 브로커가 없으면 내부 버스로 동작"""
import json


class LocalBus:
    def __init__(self):
        self.handlers = []

    def subscribe(self, handler):
        self.handlers.append(handler)

    def publish(self, message):
        for handler in self.handlers:
            handler(message)


class MqttBus(LocalBus):
    def __init__(self, host, port, topic):
        import paho.mqtt.client as mqtt

        super().__init__()
        self.topic = topic
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.client.on_connect = lambda client, *_: client.subscribe(topic)
        self.client.on_message = lambda _c, _u, msg: LocalBus.publish(self, json.loads(msg.payload))
        self.client.connect(host, port)
        self.client.loop_start()

    def publish(self, message):
        if self.client.is_connected():
            self.client.publish(self.topic, json.dumps(message))
        else:
            super().publish(message)


def create_bus(config):
    try:
        return MqttBus(config["host"], config["port"], config["topic"])
    except (ImportError, OSError):
        return LocalBus()
