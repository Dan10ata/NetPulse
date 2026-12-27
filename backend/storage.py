
telemetry_data = []
communication_logs = []

MAX_HISTORY = 1000


def save_telemetry(message):

    telemetry_data.append(message)

    # Keep only the latest 1000 measurements
    if len(telemetry_data) > MAX_HISTORY:
        telemetry_data.pop(0)


def save_log(log_entry):

    communication_logs.append(log_entry)

    if len(communication_logs) > MAX_HISTORY:
        communication_logs.pop(0)
