from datetime import datetime, timedelta, timezone
from data_quality import assess

start = datetime(2024, 1, 1, tzinfo=timezone.utc)
print(assess([(start, 1.0), (start + timedelta(hours=3), 2.0)], timedelta(hours=1)))
