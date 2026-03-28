#!/usr/bin/env python3
"""union_find - Disjoint set (Union-Find) with path compression and rank."""
import sys, random, time

class UnionFind:
    def __init__(self, n): self.parent=list(range(n)); self.rank=[0]*n; self.size=[1]*n; self.components=n
    def find(self, x):
        while self.parent[x]!=x: self.parent[x]=self.parent[self.parent[x]]; x=self.parent[x]
        return x
    def union(self, x, y):
        rx,ry=self.find(x),self.find(y)
        if rx==ry: return False
        if self.rank[rx]<self.rank[ry]: rx,ry=ry,rx
        self.parent[ry]=rx; self.size[rx]+=self.size[ry]
        if self.rank[rx]==self.rank[ry]: self.rank[rx]+=1
        self.components-=1; return True
    def connected(self, x, y): return self.find(x)==self.find(y)
    def component_size(self, x): return self.size[self.find(x)]

def demo():
    uf=UnionFind(10)
    pairs=[(0,1),(2,3),(4,5),(6,7),(8,9),(1,3),(5,7),(0,9)]
    for a,b in pairs:
        uf.union(a,b)
        print(f"  union({a},{b}) -> {uf.components} components")
    print(f"\n  connected(0,3): {uf.connected(0,3)}")
    print(f"  connected(0,4): {uf.connected(0,4)}")
    groups={}
    for i in range(10): groups.setdefault(uf.find(i),[]).append(i)
    for root,members in groups.items(): print(f"  Group: {members}")

def bench(n=1000000):
    uf=UnionFind(n)
    start=time.time()
    for _ in range(n): uf.union(random.randint(0,n-1),random.randint(0,n-1))
    print(f"  {n:,} unions: {(time.time()-start)*1000:.0f}ms, {uf.components} components")

def main():
    args=sys.argv[1:]
    if not args or args[0]=='demo': demo()
    elif args[0]=='bench': bench(int(args[1]) if len(args)>1 else 1000000)

if __name__=='__main__': main()
