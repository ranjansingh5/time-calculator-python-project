def add_time(start, duration, day=None):
    
    # Split start time
    time, period = start.split()
    start_hour, start_minute = map(int, time.split(":"))

    # Convert start time to 24-hour format
    if period == "PM" and start_hour != 12:
        start_hour += 12
    if period == "AM" and start_hour == 12:
        start_hour = 0

    # Split duration
    dur_hour, dur_minute = map(int, duration.split(":"))

    # Add minutes and handle overflow to hours
    total_minutes = start_minute + dur_minute
    extra_hour = total_minutes // 60
    final_minute = total_minutes % 60

    # Add hours
    total_hours = start_hour + dur_hour + extra_hour
    days_later = total_hours // 24
    final_hour_24 = total_hours % 24

    # Convert back to 12-hour format
    if final_hour_24 == 0:
        final_hour = 12
        final_period = "AM"
    elif final_hour_24 < 12:
        final_hour = final_hour_24
        final_period = "AM"
    elif final_hour_24 == 12:
        final_hour = 12
        final_period = "PM"
    else:
        final_hour = final_hour_24 - 12
        final_period = "PM"

    # Format minute with leading zero
    final_minute_str = str(final_minute).rjust(2, "0")

    # Handle day of week
    if day:
        days = ["Monday", "Tuesday", "Wednesday", "Thursday",
                "Friday", "Saturday", "Sunday"]
        day_index = days.index(day.capitalize())
        final_day = days[(day_index + days_later) % 7]
        day_part = f", {final_day}"
    else:
        day_part = ""

    # Handle days later text
    if days_later == 1:
        day_text = " (next day)"
    elif days_later > 1:
        day_text = f" ({days_later} days later)"
    else:
        day_text = ""

    # Final formatted time
    return f"{final_hour}:{final_minute_str} {final_period}{day_part}{day_text}"



# Example usage:
print(add_time('3:30 PM', '2:12'))
print(add_time('11:55 AM', '3:12'))
print(add_time('10:10 PM', '3:30'))
print(add_time('11:43 PM', '24:20', 'tueSday'))
print(add_time('6:30 PM', '205:12'))
