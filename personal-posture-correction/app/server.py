"""대시보드: 시연 화면, 실시간 상태(SSE), 통계 API"""
import json
import queue
import time
from pathlib import Path

from flask import Flask, Response, jsonify, send_from_directory

WEB = Path(__file__).resolve().parent.parent / "web"


def create_app(bus, store):
    app = Flask(__name__)
    listeners = []

    def fan_out(message):
        for q in list(listeners):
            if not q.full():
                q.put(message)

    bus.subscribe(fan_out)

    @app.get("/")
    def live():
        return send_from_directory(WEB, "live.html")

    @app.get("/demo")
    def demo():
        return send_from_directory(WEB, "demo.html")

    @app.get("/api/summary")
    def summary():
        return jsonify(store.summary(since=time.time() - 86400))

    @app.get("/api/stream")
    def stream():
        q = queue.Queue(maxsize=50)
        listeners.append(q)

        def events():
            try:
                while True:
                    yield f"data: {json.dumps(q.get())}\n\n"
            finally:
                listeners.remove(q)

        return Response(events(), mimetype="text/event-stream")

    return app
