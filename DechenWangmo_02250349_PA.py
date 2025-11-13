# Linear Search: Search by ID or Name (unsorted)
# Binary Search: Search by ID only (sorted numeric data)

def linear_search(students, target):
    """Search by name or ID — works with any unsorted data."""
    found = []
    for i, (student_id, name) in enumerate(students):
        if str(target).lower() == str(name).lower() or str(target) == str(student_id):
            found.append((i, student_id, name))
    return found


def binary_search(students, target_id):
    """Search only by student ID — requires sorted list of IDs."""
    low = 0
    high = len(students) - 1

    while low <= high:
        mid = (low + high) // 2
        mid_id = students[mid][0]

        if mid_id == target_id:
            return mid, students[mid][0], students[mid][1]
        elif mid_id < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None


def get_student_list():
    """Collect student ID and name pairs from the user."""
    students = []
    print("\n📋 Enter student data (e.g., 100 Dechen). Type 'done' when finished:")
    while True:
        data = input("→ ").strip()
        if data.lower() == 'done':
            break
        try:
            parts = data.split()
            if len(parts) < 2:
                print("⚠️ Please enter both an ID and a Name (e.g., 102 Sonam).")
                continue
            student_id = int(parts[0])
            name = " ".join(parts[1:])
            students.append((student_id, name))
        except ValueError:
            print("⚠️ Invalid input. Student ID must be a number.")
    return students


def main():
    print(" 🔎 Welcome to the Student Search Program ")

    while True:
        print("!!! Please select a search method:")
        print("1️⃣  Linear Search — Search by student name or ID (unsorted)")
        print("2️⃣  Binary Search — Search by student ID only (sorted numeric data)")
        print("3️⃣  Exit")

        choice = input("Enter your choice (1–3): ").strip()

        if choice == '3':
            print("\n Thank you for using the Student Search Program. Goodbye!\n")
            break

        elif choice == '1':
            while True:  # Loop to allow repeating Linear Search
                print("\n👤 LINEAR SEARCH MODE")
                students = get_student_list()
                if not students:
                    print("⚠️ No student data entered. Returning to menu.\n")
                    break

                target = input("\n🔍 Enter a Student Name or ID to search: ").strip()
                found = linear_search(students, target)

                print("Search Results 📈📉")
                if found:
                    for pos, sid, name in found:
                        print(f"✅ Student {name} with ID {sid} was found at position {pos + 1} in your list.")
                else:
                    print(f"❌ No student with the name or ID '{target}' was found in the list.")
                print("-------------------------\n")

                repeat = input("Do you want to perform another Linear Search? (y/n): ").strip().lower()
                if repeat != 'y':
                    break

        elif choice == '2':
            while True:  # Loop to allow repeating Binary Search
                print("👥 BINARY SEARCH MODE (IDs Only)")
                students = get_student_list()
                if not students:
                    print("⚠️ No student data entered. Returning to menu.\n")
                    break

                # Sort list by ID
                students.sort(key=lambda x: x[0])
                print(f"\n✅ The student list has been sorted by ID: {[sid for sid, _ in students]}")

                try:
                    target_id = int(input("\n🔍 Enter the Student ID to search for: "))
                except ValueError:
                    print("⚠️ Invalid input. Student ID must be a number.")
                    continue

                result = binary_search(students, target_id)

                print("\n📉📈 --- Search Results ---")
                if result:
                    pos, sid, name = result
                    print(f"✅ Student {name} with ID {sid} was found at position {pos + 1} in the sorted list.")
                else:
                    print(f"❌ No student with ID {target_id} was found in the sorted list.")
                print(".............................................................................................\n")

                repeat = input("Do you want to perform another Binary Search? (y/n): ").strip().lower()
                if repeat != 'y':
                    break

        else:
            print("⚠️ Invalid option. Please choose between 1 and 3.\n")


if __name__ == "__main__":
    main()
