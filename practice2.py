class Task:
    def __init__(self, id, title, completed=False):
        self.id = id
        self.title = title
        self.completed = completed
    
    def __repr__(self):
        status = '✔️' if self.completed else '❌'
        return f"{self.id}: {self.title} {status}"

class TodoList:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def add_task(self, title):
        task = Task(self.next_id, title)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_task(self, id):
        return self.tasks.get(id, None)

    def update_task(self, id, new_title=None, completed=None):
        if id in self.tasks:
            if new_title is not None:
                self.tasks[id].title = new_title
            if completed is not None:
                self.tasks[id].completed = completed
            return True
        return False

    def delete_task(self, id):
        if id in self.tasks:
            del self.tasks[id]
            return True
        return False

    def list_tasks(self):
        return list(self.tasks.values())

# if __name__ == "__main__":
#     todo = TodoList()
#     t1 = todo.add_task("Do leetcode!!!")
#     t2 = todo.add_task("Touch grass!!!!")
#     for task in todo.list_tasks():
#         print(task)

#     todo.update_task(t1.id, completed=True)
#     print(todo.get_task(t1.id))  # expect: 1: Do leetcode

import shlex

HELP = (
    "Commands:\n"
    "  add <title>          - Add a new task\n"
    "  get <id>             - Get task details\n"
    "  update <id> [title] [completed] - Update task title or completion status\n"
    "  delete <id>          - Delete a task\n"
    "  list                 - List all tasks\n"
    "  help                 - Show this help message\n"
    "  exit                 - Exit the program\n"
)

def handle_command(todo: TodoList, line: str):
    args = shlex.split(line)
    if not args: return ""
    cmd = args[0].lower()

    if cmd == "add" and len(args) >= 2:
        title = " ".join(args[1:])
        task = todo.add_task(title)
        return f"Added: {task}"

    elif cmd == "list":
        tasks = todo.list_tasks()
        return "\n".join(str(task) for task in tasks) if tasks else "No tasks found."

    elif cmd in ('done', 'undone'):
        tid = int(args[1])
        completed = todo.update_task(tid, completed=(cmd == 'done'))
        if not completed: raise KeyError(f"Task {tid} not found.")
        return f"Updated: {todo.get_task(tid)}"

    elif cmd == "edit":
        tid = int(args[1])
        new_title = " ".join(args[2:])
        completed = todo.update_task(tid, new_title=new_title)
        if not completed: raise KeyError("No such id")
        return f"Renamed: {todo.get_task(tid)}"

    elif cmd == "delete":
        tid = int(args[1])
        if not delete_task(tid): raise KeyError("No such id")
        return f"Deleted: {tid}"


def main():
    todo = TodoList()
    print("Todo CLI — type 'help' for commands.")
    while True:
        try:
            line = input("> ")
        except EOFError:
            print()    # newline on Ctrl+D
            break
        try:
            out = handle_command(todo, line)
        except (ValueError, KeyError) as e:
            print(f"Error: {e}")
            continue
        if out == "__EXIT__":
            print("Bye!")
            break
        if out:
            print(out)

if __name__ == "__main__":
    main()
        