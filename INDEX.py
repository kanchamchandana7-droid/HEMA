
subjects = {
    "Math": "Dr. Rao",
    "Physics": "Dr. Sharma",
    "Chemistry": "Dr. Gupta",
    "English": "Dr. Mehta",
    "Computer": "Dr. Singh"
}

classrooms = ["Room 101", "Room 102", "Lab 1"]
time_slots = ["9-10", "10-11", "11-12", "1-2", "2-3"]

# List of all faculty
all_faculty = list(subjects.values())

# Example: Faculty who are absent today
absent_faculty = ["Dr. Sharma", "Dr. Mehta"]   # you can change this list

faculty_schedule = {}
room_schedule = {}
timetable = []

# -------------------- FUNCTIONS --------------------

def is_available(faculty, room, slot):
    if (faculty, slot) in faculty_schedule:
        return False
    if (room, slot) in room_schedule:
        return False
    return True

# Find another free faculty if original is absent
def get_replacement_faculty(slot):
    for faculty in all_faculty:
        if faculty not in absent_faculty and (faculty, slot) not in faculty_schedule:
            return faculty
    return None

# -------------------- SCHEDULING --------------------

def schedule_classes():
    for subject, faculty in subjects.items():
        scheduled = False

        for slot in time_slots:
            for room in classrooms:

                # If original faculty is absent → find replacement
                if faculty in absent_faculty:
                    replacement = get_replacement_faculty(slot)
                    if replacement is None:
                        continue
                    faculty_used = replacement
                else:
                    faculty_used = faculty

                if is_available(faculty_used, room, slot):
                    timetable.append({
                        "Subject": subject,
                        "Faculty": faculty_used,
                        "Room": room,
                        "Time": slot
                    })

                    faculty_schedule[(faculty_used, slot)] = True
                    room_schedule[(room, slot)] = True
                    scheduled = True
                    break

            if scheduled:
                break

        if not scheduled:
            print(f"❌ Could not schedule {subject}")

schedule_classes()

# -------------------- DISPLAY --------------------

print("\n📅 FINAL TIMETABLE (With Automatic Faculty Replacement)\n")
for entry in timetable:
    print(f"{entry['Time']} | {entry['Subject']} | {entry['Faculty']} | {entry['Room']}")

print("\n🚫 Absent Faculty Today:", absent_faculty)