#todo list cli which does these things: 1. add tasks, 2. view tasks, 3. mark it as done/not done, 
# 4. save the tasks to a file, 5. load the tasks when program starts

tasks = []

while True:
    print('1. Add task ' \
    '2. View task ' \
    '3. Remove task ' \
    '4. Mark as Done')
    
    ch = int(input('Enter your desired choice: '))
    
    if ch==1:
        title=input('Enter the task:')
        task = dict(title=title, done= False)
        tasks.append(task)
    
    #pretty printing tasks
    elif ch==2:
        for i, task in enumerate(tasks, start=1):
            #status = '✓' if task['done'] else ' '
            if task['done'] == True:
                status = '✓'
            else:
                status = ' ' 
            print(f'{i}. [{status}] {task['title']}')
        #print(tasks)
    
    #today we're focusing on the task to be removed, which accepts the position of the task 
    # and pops it from the tasks list
    elif ch==3:
        n = int(input('Enter the task no. to be removed: '))

        if 1<= n <=len(tasks):
            removed_task = tasks.pop(n-1)
            print(f'Removed task: {removed_task['title']}')
        else:
            print('Task not found!')
    #--------------------------------------------------------

    elif ch==4:
            n = int(input('Enter the completed task no. : '))
            if 1<= n <=len(tasks):
                tasks[n-1]['done'] = True
            else:
                print('Invalid task number!')

        

    else:
        print('Invalid Choice!')

