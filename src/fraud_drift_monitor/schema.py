"""Canonical column names and constants shared by every module.

The column names match the companion tool ``fraud-stream-detector`` so that
scored transactions from that tool can be monitored here without renaming.
"""

TIME = "event_time"        # seconds since the start of the dataset (float)
AMOUNT = "amount"          # transaction amount in US dollars (float)
LABEL = "is_fraud"         # 1 = fraud, 0 = legitimate (int)
TRANSACTION_ID = "transaction_id"

SCORE = "score"            # model fraud score in [0, 1] (float)
ALERT = "is_alert"         # 1 = the model raised an alert for review (int)
WINDOW = "window"          # integer index of the monitoring window (int)

REQUIRED_COLUMNS = (TRANSACTION_ID, TIME, AMOUNT, LABEL)

# A "month" for reporting false alarms per month: 30 days, in seconds.
# Public fraud datasets have relative timestamps, not calendar dates, so a
# fixed-length month is used throughout.
SECONDS_PER_DAY = 86_400
SECONDS_PER_MONTH = 30 * SECONDS_PER_DAY
