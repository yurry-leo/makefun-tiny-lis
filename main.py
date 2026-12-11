import os
from bisect import*
i=os.listdir('/input')[0]
*a,=map(int,open('/input/'+i).read().split())
p=1;f=open('/output/'+i[:-2]+'out','w')
for _ in[0]*a[0]:
 n=a[p];p+=1;d=[]
 for x in a[p:p+n]:d[(j:=bisect_left(d,x)):j+1]=x,
 print(len(d),file=f);p+=n
