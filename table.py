def print_log_report(total_entries, total_errors, total_info,
                     total_warnings, total_other,
                     bug_percentage, status_log):

    rows = [
        ("Total log entries", total_entries),
        ("Total errors", total_errors),
        ("Total info", total_info),
        ("Total warnings", total_warnings),
        ("Total other", total_other),
        ("Error percentage", f"{bug_percentage:.2f}%"),
        ("Log status", status_log)
    ]

    col1_width = 22
    col2_width = 14

    border = "+" + "-" * col1_width + "+" + "-" * col2_width + "+"

    print("REPORT SUMMARY")
    print(border)
    print(f"| {'Detail'.ljust(col1_width-1)}| {'Count/result'.ljust(col2_width-1)}|")
    print(border)

    for label, value in rows:
        print(f"| {str(label).ljust(col1_width-1)}| {str(value).ljust(col2_width-1)}|")

    print(border)




