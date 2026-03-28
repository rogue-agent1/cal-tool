#!/usr/bin/env python3
"""cal_tool - Display calendar months with highlighting."""
import sys, calendar
from datetime import date

def show_month(year, month, highlight=None):
    cal = calendar.TextCalendar(calendar.SUNDAY)
    lines = cal.formatmonth(year, month).splitlines()
    if highlight:
        for i, line in enumerate(lines):
            day_str = f" {highlight} " if highlight < 10 else f" {highlight}"
            if day_str in line or line.endswith(f" {highlight}"):
                line = line.replace(f" {highlight} ", f" \033[7m{highlight}\033[0m ").replace(f" {highlight}\n", f" \033[7m{highlight}\033[0m\n")
                lines[i] = line
    print('\n'.join(lines))

def show_year(year):
    print(calendar.TextCalendar(calendar.SUNDAY).formatyear(year))

def main():
    args = sys.argv[1:]
    today = date.today()
    if not args:
        show_month(today.year, today.month, today.day)
    elif len(args) == 1 and args[0].isdigit() and int(args[0]) > 12:
        show_year(int(args[0]))
    elif len(args) >= 2:
        show_month(int(args[1]) if len(args)>1 else today.year, int(args[0]))
    elif args[0] in ('-h','--help'):
        print("Usage: cal_tool.py [MONTH YEAR] | cal_tool.py YEAR")

if __name__ == '__main__': main()
