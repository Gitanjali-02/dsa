def b_search(a,key):
    low=0
    high=len(a)-1
    
    while(low<=high):
        mid=(low+high)//2
        if key==a[mid]:
            print("found")
            return
        elif key>a[mid]:
            low=mid+1
        else:
            high=mid-1
    print("not found")
a=[1,2,3,4,5,6,7]
key=5
b_search(a,key)