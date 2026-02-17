#This code reads a log file, processes the log entries, and generates a report based on the log data.
import datetime
from table import print_log_report

f = open('sample.log', 'r')
logs = f.readlines()    
f.close()
total_entries = len(logs)
total_errors = sum(1 for log in logs if "ERROR" in log)
total_info = sum(1 for log in logs if "INFO" in log)
total_warnings = sum(1 for log in logs if "WARNING" in log)
total_other = total_entries - total_errors - total_info - total_warnings

bug_percentage = (total_errors / total_entries) * 100 if total_entries > 0 else 0
if bug_percentage <= 10:
    status_log = "Low"
elif bug_percentage <= 20:   
    status_log = "Moderate" 
else:    status_log = "High"

print_log_report(total_entries, total_errors, total_info,
                 total_warnings, total_other, bug_percentage, status_log)
exit()