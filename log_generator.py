import random
import time
from datetime import datetime, timezone
from faker import Faker

fake = Faker()

MODELS = [
    "sdxl-turbo",
    "flux-dev",
    "stable-diffusion-3",
    "whisper-large",
    "musicgen-melody"
]


def generate_log():
    model = random.choice(MODELS)
    latency_ms = random.randint(80, 2000)
    status_code = random.choices(
        [200, 200, 200, 500, 429], weights=[70, 10, 10, 7, 3])[0]
    gpu_load = round(random.uniform(20.0, 99.0), 2)
    tokens_in = random.randint(10, 500)
    tokens_out = random.randint(50, 1000)

    return {
        "request_id": fake.uuid4(),
        "timestamp": datetime.now(timezone.utc),
        "model_id": model,
        "latency_ms": latency_ms,
        "status_code": status_code,
        "error_type": "timeout" if status_code == 500 else None,
        "gpu_load": gpu_load,
        "tokens_in": tokens_in,
        "tokens_out": tokens_out,
        "user_id": fake.uuid4()
    }


if __name__ == "__main__":
    print("Starting fake platform log generator...\n")
    for i in range(5):
        log = generate_log()
        print(log)
        print("---")
        time.sleep(0.5)
