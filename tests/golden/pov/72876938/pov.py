class Tree(list):
 def __init__(s,l,c=[]):s+=sum(c,[l])
 def f(s,n,b=0,e="Tree could not be reoriented"):
  if n in s:return b and s.f(b,0,"No path found")or s
  raise ValueError(e)
 __eq__=zip;from_pov=path_to=f