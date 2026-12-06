import numpy as np
from truss import *
d = design('Pratt', 2.0, 'Aluminum 6061-T6')
nodes, mem, A, E = d['nodes'], d['members'], d['A'], d['matprops']['E']
# independent direct-stiffness solution
nn=len(nodes); K=np.zeros((2*nn,2*nn))
for (i,j),a,L in zip(mem,A,d['L']):
    c,s=(nodes[j]-nodes[i])/L; k=a*E/L*np.outer([-c,-s,c,s],[-c,-s,c,s])
    idx=[2*i,2*i+1,2*j,2*j+1]; K[np.ix_(idx,idx)]+=k
fixed=[2*d['pin'],2*d['pin']+1,2*d['roller']+1]; free=[q for q in range(2*nn) if q not in fixed]
u=np.zeros(2*nn); u[free]=np.linalg.solve(K[np.ix_(free,free)], d['loads'].reshape(-1)[free])
Nk=[a*E/L*np.dot((nodes[j]-nodes[i])/L, u[2*j:2*j+2]-u[2*i:2*i+2]) for (i,j),a,L in zip(mem,A,d['L'])]
print('max member-force diff (N):', np.abs(np.array(Nk)-d['N']).max())
print('midspan defl stiffness vs unit-load (mm):', -u[2*3+1]*1e3, d['defl'][3]*1e3)
W=-d['loads'][:,1].sum(); print('total load per truss N', W, 'reactions', d['R'])
# hand check: midspan bottom chord ~ M/h with UDL 15kN only
print('hand M/h (ped only) kN:', 1.25*144/8/2.0, ' computed incl SW:', d['N'][2]/1e3)
print('self weight per truss kg', d['mass_truss'])
