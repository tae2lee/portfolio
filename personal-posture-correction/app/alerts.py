"""부저/진동 모터 (라즈베리파이 GPIO). 없으면 콘솔 출력"""


class Alerter:
    PATTERN = {"TURTLE_NECK": (2, 0.15), "SLOUCH": (1, 0.4), "CROSS_LEG": (3, 0.1), "ANOMALY": (1, 0.25)}

    def __init__(self, sound=True, vibration=True, buzzer_pin=18, motor_pin=23):
        self.devices = []
        try:
            from gpiozero import Buzzer, OutputDevice

            if sound:
                self.devices.append(Buzzer(buzzer_pin))
            if vibration:
                self.devices.append(OutputDevice(motor_pin))
        except Exception:  # 라즈베리파이가 아닌 환경
            self.devices = []

    def fire(self, name):
        import threading
        import time

        count, duration = self.PATTERN.get(name, (1, 0.25))
        if not self.devices:
            print(f"[경고] {name}")
            return

        def run():
            for _ in range(count):
                for d in self.devices:
                    d.on()
                time.sleep(duration)
                for d in self.devices:
                    d.off()
                time.sleep(0.12)

        threading.Thread(target=run, daemon=True).start()
