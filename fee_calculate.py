from datetime import datetime
import math

start = datetime.strptime("2025-10-24 08:00", "%Y-%m-%d %H:%M")
end = datetime.strptime("2025-10-24 10:01", "%Y-%m-%d %H:%M")

duration = end-start
total_minute = duration.total_seconds()/60
nights = (end.date()-start.date()).days

# Free for the first 2 hours
free_hour = 2
free_minute = free_hour*60
# Then, 100 yen for every 6 hours
fee_unit = 100
hour_unit = 6
minute_unit = hour_unit*60

#calculate fee
chargeable_time = total_minute - free_minute
if chargeable_time <= 0:
    fee = 0
else:
    blocks = math.ceil(chargeable_time/minute_unit)
    fee = blocks*fee_unit

#convert back to hours and minutes
total_hour = int(total_minute//60)
remaining_min = int(total_minute%60)

#Report
print(f"--------📃 Parking Receipt--------")
print(f"🕛 Start Time: {start.strftime('%Y-%m-%d %H:%M')}")
print(f"🕝 End Time: {end.strftime('%Y-%m-%d %H:%M')}")
print(f"⌛ Duration: {total_hour} hours {remaining_min} minutes")
print(f"🌙 Nights Spanned: {nights}")
print(f"💰 Parking Fee: ¥{fee}")