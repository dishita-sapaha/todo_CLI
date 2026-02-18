#todo list cli which does these things: 1. add tasks, 2. view tasks, 3. mark it as done/not done, 
# 4. save the tasks to a file, 5. load the tasks when program starts

#refactoring code into functions, and the while loop is gon be different, having if blocks on a simpler level.
tasks = []

while True:
    print('1. Add task ' \
    '2. View task ' \
    '3. Remove task ' \
    '4. Mark as Done')
    
    ch = int(input('Enter your desired choice: '))

    def add_tasks(tasks):
        title=input('Enter the task:')
        task = dict(title=title, done= False)
        tasks.append(task)
    
    def view_tasks(tasks):
        for i, task in enumerate(tasks, start=1):
            #status = '✓' if task['done'] else ' '
            if task['done'] == True:
                status = '✓'
            else:
                status = ' ' 
            print(f'{i}. [{status}] {task['title']}')

    def remove_tasks(tasks):
        n = int(input('Enter the task no. to be removed: '))

        if 1<= n <=len(tasks):
            removed_task = tasks.pop(n-1)
            print(f'Removed task: {removed_task['title']}')
        else:
            print('Task not found!')
         
    def mark_done(tasks):
            n = int(input('Enter the completed task no. : '))
            if 1<= n <=len(tasks):
                tasks[n-1]['done'] = True
            else:
                print('Invalid task number!')


    if ch==1:
        add_tasks(tasks)
    elif ch==2:
        view_tasks(tasks)
    elif ch==3:
        remove_tasks(tasks)
    elif ch==4:
        mark_done(tasks)
    else:
        print('Invalid Choice!')

