import csv
import os
from datetime import datetime

# ============================================================
# GROUP MEMBERS:
# 1. Sujan Chandra Ray
# 2. Dil Maya Tamang
# ASSIGNMENT NAME: Task Management & Productivity Analysis System
# ============================================================

# ========== GLOBAL VARIABLES ==========
tasks = []  # Will store all tasks as lists
filename = "tasks.csv"

# Status options available
VALID_STATUSES = ["Pending", "Completed", "Cancelled", "In Progress", "On Hold"]

# ========== HELPER FUNCTIONS ==========

def load_tasks_from_file():
    """Load tasks from CSV file into the tasks list"""
    global tasks
    tasks = []
    
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header row
            for row in reader:
                if len(row) == 4:  # Make sure row has all columns
                    tasks.append(row)
        print("✓ Tasks loaded successfully from file!")
    else:
        print("! No existing file found. Starting fresh.")


def save_tasks_to_file():
    """Save all tasks from tasks list to CSV file"""
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        # Write header
        writer.writerow(["Task ID", "Task Name", "Status", "Time taken (minutes)"])
        # Write all tasks
        for task in tasks:
            writer.writerow(task)
    print("✓ Tasks saved successfully to file!")


def get_next_task_id():
    """Generate the next Task ID automatically"""
    if len(tasks) == 0:
        return 1
    else:
        max_id = 0
        for task in tasks:
            task_id = int(task[0])
            if task_id > max_id:
                max_id = task_id
        return max_id + 1


def is_valid_id(task_id):
    """Check if a task ID exists"""
    for task in tasks:
        if int(task[0]) == task_id:
            return True
    return False


def find_task_index(task_id):
    """Find the index of a task by ID"""
    for i in range(len(tasks)):
        if int(tasks[i][0]) == task_id:
            return i
    return -1


def display_status_menu():
    """Display available status options"""
    print("\n📌 Available Status Options:")
    for i, status in enumerate(VALID_STATUSES, 1):
        print(f"   {i}. {status}")


# ============================================================
# SYSTEM REQUIREMENT 1: ADD TASK (with User Import section)
# ============================================================

def add_task():
    """1. Add Task - Includes User Import for Task Name, Status, Time"""
    print("\n" + "="*60)
    print("📝 ADD NEW TASK - USER IMPORT SECTION")
    print("="*60)
    
    # === USER IMPORT SECTION ===
    print("\n▶ USER IMPORT: Please enter task details below:")
    
    # 1. Import Task Name
    task_name = input("   → Task Name: ").strip()
    if task_name == "":
        print("   ✗ Task name cannot be empty!")
        return
    
    # 2. Import Status (with options)
    print("\n   → Status Options:")
    display_status_menu()
    status_choice = input("   → Select status (1-5) or enter custom status: ").strip()
    
    # Process status import
    if status_choice.isdigit() and 1 <= int(status_choice) <= len(VALID_STATUSES):
        status = VALID_STATUSES[int(status_choice) - 1]
    else:
        status = status_choice.title()  # Allow custom status
    
    # 3. Import Time taken
    time_taken = input("   → Time taken (in minutes): ").strip()
    try:
        time_taken = float(time_taken)
        if time_taken < 0:
            print("   ✗ Time cannot be negative!")
            return
    except ValueError:
        print("   ✗ Invalid input! Please enter a number.")
        return
    
    # Auto-generate Task ID
    new_id = get_next_task_id()
    
    # Create new task
    new_task = [str(new_id), task_name, status, str(time_taken)]
    tasks.append(new_task)
    
    # Save to file
    save_tasks_to_file()
    
    print(f"\n✓ Task added successfully!")
    print(f"  └─ Task ID: {new_id} (Auto-generated)")
    print(f"  └─ Task Name: {task_name}")
    print(f"  └─ Status: {status}")
    print(f"  └─ Time: {time_taken} minutes")


# ============================================================
# SYSTEM REQUIREMENT 2: UPDATE TASK STATUS (BULK UPDATE)
# ============================================================

def update_task_status():
    """2. Update Task Status - Supports multiple tasks at once"""
    print("\n" + "="*60)
    print("🔄 UPDATE TASK STATUS - BULK UPDATE AVAILABLE")
    print("="*60)
    
    if len(tasks) == 0:
        print("! No tasks to update!")
        return
    
    # Show all tasks first
    view_tasks()
    
    # Display status options
    display_status_menu()
    
    # Ask for new status
    print("\n▶ Select new status for task(s):")
    status_choice = input("   → Enter status (1-5) or type custom status: ").strip()
    
    if status_choice.isdigit() and 1 <= int(status_choice) <= len(VALID_STATUSES):
        new_status = VALID_STATUSES[int(status_choice) - 1]
    else:
        new_status = status_choice.title()
    
    # === BULK UPDATE SECTION ===
    print(f"\n▶ You are about to update tasks to: {new_status}")
    print("   Enter Task IDs separated by commas (e.g., 1,2,3)")
    print("   Or type 'all' to update all tasks")
    
    bulk_input = input("   → Task IDs: ").strip()
    
    updated_count = 0
    failed_ids = []
    
    if bulk_input.lower() == 'all':
        # Update all tasks
        for i in range(len(tasks)):
            old_status = tasks[i][2]
            tasks[i][2] = new_status
            updated_count += 1
            print(f"   • Task {tasks[i][0]}: '{old_status}' → '{new_status}'")
    
    else:
        # Parse comma-separated IDs
        try:
            id_list = [int(x.strip()) for x in bulk_input.split(',')]
            
            for task_id in id_list:
                if is_valid_id(task_id):
                    index = find_task_index(task_id)
                    old_status = tasks[index][2]
                    tasks[index][2] = new_status
                    updated_count += 1
                    print(f"   • Task {task_id}: '{old_status}' → '{new_status}'")
                else:
                    failed_ids.append(task_id)
        except ValueError:
            print("   ✗ Invalid input format!")
            return
    
    # Save changes
    if updated_count > 0:
        save_tasks_to_file()
        print(f"\n✓ Successfully updated {updated_count} task(s) to '{new_status}'!")
    
    if failed_ids:
        print(f"   ⚠ Could not find tasks with IDs: {failed_ids}")


# ============================================================
# SYSTEM REQUIREMENT 3: DELETE TASK
# ============================================================

def delete_task():
    """3. Delete Task"""
    print("\n" + "="*60)
    print("🗑 DELETE TASK")
    print("="*60)
    
    if len(tasks) == 0:
        print("! No tasks to delete!")
        return
    
    view_tasks()
    
    try:
        task_id = int(input("\n▶ Enter Task ID to delete: ").strip())
    except ValueError:
        print("✗ Invalid input! Please enter a number.")
        return
    
    if not is_valid_id(task_id):
        print(f"✗ Task with ID {task_id} not found!")
        return
    
    index = find_task_index(task_id)
    task_name = tasks[index][1]
    
    confirm = input(f"   Are you sure you want to delete '{task_name}'? (y/n): ").strip()
    
    if confirm.lower() == 'y':
        tasks.pop(index)
        save_tasks_to_file()
        print(f"✓ Task {task_id} deleted successfully!")
    else:
        print("   Deletion cancelled.")


# ============================================================
# SYSTEM REQUIREMENT 4: VIEW TASKS
# ============================================================

def view_tasks():
    """4. View All Tasks"""
    print("\n" + "="*70)
    print("📋 ALL TASKS - TASK MANAGEMENT SYSTEM")
    print("="*70)
    
    if len(tasks) == 0:
        print("   No tasks found. Add some tasks first!")
        return
    
    # Print table header
    print(f"\n{'ID':<6} {'Task Name':<30} {'Status':<15} {'Time (min)':<12}")
    print("-" * 70)
    
    # Print each task
    for task in tasks:
        task_id = task[0]
        task_name = task[1]
        status = task[2]
        time_taken = task[3]
        
        # Truncate long names
        if len(task_name) > 28:
            task_name = task_name[:25] + "..."
        
        print(f"{task_id:<6} {task_name:<30} {status:<15} {time_taken:<12}")
    
    print("-" * 70)
    print(f"Total Tasks: {len(tasks)}")


# ============================================================
# ANALYSIS PART: Productivity Calculations
# ============================================================

def calculate_total_tasks_completed():
    """Count completed tasks"""
    count = 0
    for task in tasks:
        if task[2] == "Completed":
            count += 1
    return count


def calculate_pending_tasks():
    """Count pending tasks (Pending + In Progress + On Hold)"""
    count = 0
    pending_statuses = ["Pending", "In Progress", "On Hold"]
    for task in tasks:
        if task[2] in pending_statuses:
            count += 1
    return count


def calculate_productivity_percentage():
    """Calculate productivity percentage"""
    total = len(tasks)
    if total == 0:
        return 0
    completed = calculate_total_tasks_completed()
    return (completed / total) * 100


def calculate_average_time():
    """Calculate average time per task"""
    if len(tasks) == 0:
        return 0
    total_time = sum(float(task[3]) for task in tasks)
    return total_time / len(tasks)


def show_analysis():
    """Display all analysis results"""
    print("\n" + "="*60)
    print("📊 PRODUCTIVITY ANALYSIS REPORT")
    print("="*60)
    
    total_tasks = len(tasks)
    completed = calculate_total_tasks_completed()
    pending = calculate_pending_tasks()
    productivity = calculate_productivity_percentage()
    avg_time = calculate_average_time()
    
    print(f"\n📌 Total tasks:              {total_tasks}")
    print(f"✅ Completed tasks:          {completed}")
    print(f"⏳ Pending/Active tasks:     {pending}")
    print(f"📈 Productivity percentage:  {productivity:.1f}%")
    print(f"⏱  Average time per task:    {avg_time:.1f} minutes")
    
    # Rating based on productivity
    print("\n" + "-"*60)
    if productivity >= 80:
        print("🏆 Excellent productivity! Keep it up!")
    elif productivity >= 60:
        print("👍 Good productivity! Room for improvement.")
    elif productivity >= 40:
        print("📊 Average productivity. Try to complete more tasks.")
    else:
        print("⚠️ Low productivity. Focus on completing pending tasks.")
    print("="*60)


def export_report():
    """Export productivity report to a separate CSV file"""
    if len(tasks) == 0:
        print("\n! No tasks to export! Add some tasks first.")
        return
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_filename = f"productivity_report_{timestamp}.csv"
    
    total = len(tasks)
    completed = calculate_total_tasks_completed()
    pending = calculate_pending_tasks()
    productivity = calculate_productivity_percentage()
    avg_time = calculate_average_time()
    
    with open(report_filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["="*40])
        writer.writerow(["TASK MANAGEMENT PRODUCTIVITY REPORT"])
        writer.writerow(["="*40])
        writer.writerow(["Report Generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
        writer.writerow([])
        writer.writerow(["METRIC", "VALUE"])
        writer.writerow(["Total Tasks", total])
        writer.writerow(["Completed Tasks", completed])
        writer.writerow(["Pending/Active Tasks", pending])
        writer.writerow(["Productivity Percentage", f"{productivity:.1f}%"])
        writer.writerow(["Average Time Per Task", f"{avg_time:.1f} minutes"])
        writer.writerow([])
        writer.writerow(["STATUS BREAKDOWN:"])
        
        # Status breakdown
        status_counts = {}
        for task in tasks:
            status = task[2]
            status_counts[status] = status_counts.get(status, 0) + 1
        
        for status, count in status_counts.items():
            writer.writerow([f"  - {status}", count])
    
    print(f"\n✓ Productivity report exported to '{report_filename}'")


# ============================================================
# MAIN MENU
# ============================================================

def show_menu():
    """Display the main menu"""
    print("\n" + "="*60)
    print("    TASK MANAGEMENT & PRODUCTIVITY SYSTEM")
    print("="*60)
    print("  1.  Add Task (User Import)")
    print("  2.  Update Task Status (Bulk Update)")
    print("  3.  Delete Task")
    print("  4.  View All Tasks")
    print("  5.  View Productivity Analysis")
    print("  6.  Export Productivity Report")
    print("  7.  Exit")
    print("="*60)


def main():
    """Main program loop"""
    print("\n" + "="*60)
    print("  WELCOME TO TASK MANAGEMENT SYSTEM")
    print("  Group:  Sujan Chandra Ray, Dil Maya Tamang")
    print("="*60)
    
    load_tasks_from_file()
    
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            add_task()
        elif choice == "2":
            update_task_status()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            view_tasks()
        elif choice == "5":
            show_analysis()
        elif choice == "6":
            export_report()
        elif choice == "7":
            print("\n" + "="*60)
            print("  Thank you for using the Task Management System!")
            print("  Goodbye! 👋")
            print("="*60)
            break
        else:
            print("\n✗ Invalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
