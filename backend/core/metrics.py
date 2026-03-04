"""Monitoring and observability."""
from prometheus_client import Counter, Histogram

task_counter = Counter('tasks_total', 'Total tasks')
execution_time = Histogram('task_duration_seconds', 'Task duration')
