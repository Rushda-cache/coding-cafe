"""Pre-work starter: TimeSlot and free_slots.

Paste the finished class and function into the CodeRunner question on Moodle.
Standard library only.
"""
from datetime import datetime, timedelta


class TimeSlot:
    """A block of time from start (inclusive) to end (exclusive)."""

    def __init__(self, start, end):
        if end <= start:
            raise ValueError("a TimeSlot must end after it starts")
        self.start = start
        self.end = end

    def __repr__(self):
        return f"TimeSlot({self.start:%d-%m %H:%M} -> {self.end:%d-%m %H:%M})"

    def __lt__(self, other):
        # lets sorted() order slots: earlier start first; if equal, earlier end first
        return (self.start, self.end) < (other.start, other.end)

    def duration_minutes(self):
        """Length of the slot in whole minutes."""
        return int((self.end - self.start).total_seconds() // 60)

    def overlaps(self, other):
        return self.start < other.end and other.start < self.end

    


def free_slots(busy, window, min_minutes=0):
    result = []
    current = window.start

    for slot in sorted(busy):

        if slot.end <= current:
            continue

        if slot.start >= window.end:
            break

        if slot.start > current:
            gap = TimeSlot(current, slot.start)

            if gap.duration_minutes() >= min_minutes:
                result.append(gap)

        current = max(current, slot.end)

    if current < window.end:
        gap = TimeSlot(current, window.end)

        if gap.duration_minutes() >= min_minutes:
            result.append(gap)

    return result


if __name__ == "__main__":
    day = TimeSlot(datetime(2026, 11, 19, 18, 0), datetime(2026, 11, 20, 2, 0))
    busy = [TimeSlot(datetime(2026, 11, 19, 21, 0), datetime(2026, 11, 19, 22, 30)),
            TimeSlot(datetime(2026, 11, 19, 19, 30), datetime(2026, 11, 19, 21, 0))]
    print(free_slots(busy, day))
    # expected: [TimeSlot(19-11 18:00 -> 19-11 19:30), TimeSlot(19-11 22:30 -> 20-11 02:00)]
