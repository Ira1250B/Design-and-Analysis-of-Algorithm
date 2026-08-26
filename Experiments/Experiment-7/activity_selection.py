def activity_selection(start,finish):
    n=len(start)
    activities=sorted(zip(start,finish,range(n)),key=lambda x:x[1])
    finish_time=-1
    selected_activity=[]
    for s,f,id in activities:
        if s>finish_time:
            finish_time=f
            selected_activity.append(id)
    print("selected Activities:  ",selected_activity)

start=[1,3,5,2,7,6]
finish=[5,6,8,4,9,8]
activity_selection(start,finish)