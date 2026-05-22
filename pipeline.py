import time
import clickhouse_connect
from log_generator import generate_log

client = clickhouse_connect.get_client(
    host='localhost',
    port=8123,
    username='default',
    password='rosa1234',
    database='runware'
)


def insert_log(log):
    row = [[
        log['request_id'],
        log['timestamp'],
        log['model_id'],
        log['latency_ms'],
        log['status_code'],
        log['error_type'],
        log['gpu_load'],
        log['tokens_in'],
        log['tokens_out'],
        log['user_id']
    ]]

    client.insert(
        'inference_logs',
        row,
        column_names=[
            'request_id', 'timestamp', 'model_id',
            'latency_ms', 'status_code', 'error_type',
            'gpu_load', 'tokens_in', 'tokens_out', 'user_id'
        ]
    )


if __name__ == "__main__":
    print("Pipeline running — sending logs to ClickHouse...\n")

    count = 0
    while True:
        log = generate_log()
        insert_log(log)
        count += 1
        print(
            f"Inserted log #{count} | model: {log['model_id']} | latency: {log['latency_ms']}ms | status: {log['status_code']}")
        time.sleep(0.5)
