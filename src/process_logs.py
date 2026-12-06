import csv
import os

input_file = "data/events.csv"
output_file = "output/daily_summary.csv"


def read_logs(file_path):
    if os.path.exists(file_path) == False:
        print("error: input file not found.")
        return None

    if os.path.getsize(file_path) == 0:
        print("error: input file is empty.")
        return None

    valid_data = []
    f = open(file_path, "r", encoding="utf-8")
    reader = csv.reader(f)
    header = next(reader, None)

    for row in reader:
        if len(row) < 5:
            continue

        event_time = row[0].strip()
        service = row[1].strip()
        level = row[2].strip()
        duration_text = row[3].strip()
        status_code = row[4].strip()

        if event_time == "" or service == "" or level == "" or duration_text == "" or status_code == "":
            continue

        try:
            duration = float(duration_text)
        except ValueError:
            continue

        if duration < 0:
            continue
        else:
            valid_data.append([service, level, duration])

    f.close()
    return valid_data


def create_summary(data, file_path):
    total_events = {}
    error_events = {}
    sum_duration = {}

    for item in data:
        service = item[0]
        level = item[1]
        duration = item[2]

        if service not in total_events:
            total_events[service] = 0
            error_events[service] = 0
            sum_duration[service] = 0

        total_events[service] = total_events[service] + 1
        sum_duration[service] = sum_duration[service] + duration

        if level == "ERROR":
            error_events[service] = error_events[service] + 1

    f = open(file_path, "w", encoding="utf-8", newline="")
    writer = csv.writer(f)
    writer.writerow(["service", "total_events", "error_events", "avg_duration_ms"])

    for service in total_events:
        total = total_events[service]
        errors = error_events[service]
        average = sum_duration[service] / total
        average = round(average, 2)
        writer.writerow([service, total, errors, average])

    f.close()


logs = read_logs(input_file)

if logs != None:
    if len(logs) == 0:
        print("error: no valid data found.")
    else:
        create_summary(logs, output_file)
        print("****************************")
        print("output file created =" , output_file)
