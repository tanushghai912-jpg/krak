clip=[0.1, -0.1, 0.9, 0.7, 0.6, 0.1, 0.0, 0.4, 0.1]
c=0
mem=False
for i in range(len(clip)):
    if clip[i]>=0.5 and mem==False:
        c+=1
        mem=True
    elif clip[i]<0.5:
        mem=False
    else:
        mem=True
print('Number of ticks: ',c)