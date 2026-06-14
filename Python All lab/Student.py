

import copy

# Global storage
storage_type = "List"
students     = []
def divider():
    print("-" * 48)
#  DISPLAY  —  changes based on chosen storage type


def show_students():
    divider()
    print(f"  Storage Type: [ {storage_type} ]")
    divider()

    if not students:
        print("  No students found.")
        divider()
        return

    # LIST 
    if storage_type == "List":
        data = list(students)          
        print(f"  {'ID':<6} {'Name':<15} {'Sex':<8} {'Score'}")
        divider()
        for s in data:
            print(f"  {s['id']:<6} {s['name']:<15} {s['sex']:<8} {s['score']}")
        print(f"\n  Raw List: {data}")

    #  TUPLE 
    elif storage_type == "Tuple":
        data = tuple(students)         
        print(f"  {'ID':<6} {'Name':<15} {'Sex':<8} {'Score'}")
        divider()
        for s in data:
            print(f"  {s['id']:<6} {s['name']:<15} {s['sex']:<8} {s['score']}")
        print(f"\n  Raw Tuple: {data}")

    #  SET 
    elif storage_type == "Set":
      
        data = {(s["id"], s["name"], s["sex"], s["score"]) for s in students}
        print(f"  {'ID':<6} {'Name':<15} {'Sex':<8} {'Score'}")
        divider()
        for item in data:
            print(f"  {item[0]:<6} {item[1]:<15} {item[2]:<8} {item[3]}")
        print(f"\n  Raw Set (unordered): {data}")

    #  DICTIONARY 
    elif storage_type == "Dictionary":
        data = {s["id"]: {"name": s["name"], "sex": s["sex"], "score": s["score"]}
                for s in students}
        print(f"  {'ID':<6} {'Name':<15} {'Sex':<8} {'Score'}")
        divider()
        for kid, val in data.items():
            print(f"  {kid:<6} {val['name']:<15} {val['sex']:<8} {val['score']}")
        print(f"\n  Raw Dict: {data}")

    divider()




def add_student():
    helper_menu('AddStudent', storage_type);
    sid   = input("  Enter ID   : ").strip()
    name  = input("  Enter Name : ").strip()
    sex   = input("  Enter Sex  : ").strip()
    score = input("  Enter Score: ").strip()

    if not sid or not name:
        print("  ID and Name cannot be empty.")
        return

    if any(s["id"] == sid for s in students):
        print(f"  ID '{sid}' already exists.")
        return

    students.append({"id": sid, "name": name, "sex": sex, "score": score})
    print(f"  Student '{name}' added.")


def remove_student():
    helper_menu('Remove', storage_type);
    sid = input("  Enter ID to remove: ").strip()

    for s in students:
        if s["id"] == sid:
            students.remove(s)
            print(f"  Student ID '{sid}' removed.")
            return

    print(f"  No student with ID '{sid}' found.")


def update_student():
    helper_menu('Update', storage_type);
    sid = input("  Enter ID to update: ").strip()

    for s in students:
        if s["id"] == sid:
            print(f"  Current -> Name: {s['name']}, Sex: {s['sex']}, Score: {s['score']}")
            new_name  = input("  New Name  (Enter to keep): ").strip()
            new_sex   = input("  New Sex   (Enter to keep): ").strip()
            new_score = input("  New Score (Enter to keep): ").strip()

            if new_name:  s["name"]  = new_name
            if new_sex:   s["sex"]   = new_sex
            if new_score: s["score"] = new_score

            print("  Student updated.")
            return

    print(f"  No student with ID '{sid}' found.")


def clear_students():
    confirm = input("  Clear ALL students? (yes/no): ").strip().lower()
    if confirm == "yes":
        students.clear()
        print("  All students cleared.")
    else:
        print("  Cancelled.")


def search_students():
    helper_menu('Search', storage_type);
    keyword = input("  Enter name or ID: ").strip().lower()

    results = [s for s in students
               if keyword in s["id"].lower() or keyword in s["name"].lower()]
    

    divider()
    if not results:
        print("  No matching students found.")
    else:
        print(f"  {'ID':<6} {'Name':<15} {'Sex':<8} {'Score'}")
        divider()
        for s in results:
            print(f"  {s['id']:<6} {s['name']:<15} {s['sex']:<8} {s['score']}")
    divider()



def helper_menu( menu,  sList):
    print(f"\n  -- {menu} Student  [Storage: {storage_type}] --")

#  CHOOSE STORAGE


def choose_storage():
    global storage_type
    print("\n  ====  Choose Storage Type  ====")
    print("  1. List       - ordered, mutable")
    print("  2. Tuple      - ordered, immutable snapshot")
    print("  3. Set        - unordered, no duplicates")
    print("  4. Dictionary - key-value pairs (key = ID)")
    divider()

    choice = input("  Select (1-4): ").strip()
    options = {"1": "List", "2": "Tuple", "3": "Set", "4": "Dictionary"}

    if choice not in options:
        print("  Invalid choice. Storage unchanged.")
        return

    storage_type = options[choice]
    print(f"  Storage set to: {storage_type}")



#  MAIN

def main():
    global storage_type

    print("\n" + "=" * 48)
    print("    Welcome to Student Management System")
    print("=" * 48)

    # Pick storage at startup
    choose_storage()

    while True:
        print(f"\n  [Storage: {storage_type}]")
        print("  1. Choose Storage")
        print("  2. Show all students")
        print("  3. Add new student")
        print("  4. Remove student")
        print("  5. Update student")
        print("  6. Clear all students")
        print("  7. Search students")
        print("  0. Exit")
        divider()

        option = input("  Select your option: ").strip()

        if   option == "1": choose_storage()
        elif option == "2": show_students()
        elif option == "3": add_student()
        elif option == "4": remove_student()
        elif option == "5": update_student()
        elif option == "6": clear_students()
        elif option == "7": search_students()
        elif option == "0":
            print("\n  Goodbye!\n")
            break
        else:
            print("  Invalid option. Please choose 0-7.")


if __name__ == "__main__":
    main()