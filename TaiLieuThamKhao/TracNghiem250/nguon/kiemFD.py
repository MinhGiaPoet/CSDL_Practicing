# Kiểm lại các câu phụ thuộc hàm / dạng chuẩn của TracNghiem250_DapAn.md bằng fd.py của repo.
# Chạy: python3 kiemFD.py   (in kết quả để so với đáp án gốc; số đầu dòng là số câu)
import os, sys
from itertools import combinations
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'DeThi', 'DeLuyen_GiuaKy', 'nguon'))
sys.dont_write_bytecode = True
from fd import closure, keys, implies, proj, S
def P(s): return [tuple(x.split('>')) for x in s.split()]
def nf(R,F):
    K=keys(R,F); prime=set().union(*K)
    G=[(S(l),S(a)) for l,r in F for a in r if a not in l]
    def sup(X): return closure(X,F)==S(R)
    bc=all(sup(l) for l,a in G)
    t3=all(sup(l) or a<=prime for l,a in G)
    # 2NF: no non-prime attr depends on a proper subset of a key
    t2=True
    for k in K:
        for a in set(R)-prime:
            for n in range(1,len(k)):
                for sub in combinations(sorted(k),n):
                    if a in closure(sub,F): t2=False
    return 'BCNF' if bc else '3NF' if t3 else '2NF' if t2 else '1NF', [''.join(sorted(k)) for k in K]
def cl(X,F): return ''.join(sorted(closure(X,F)))
def imp(F,s): l,r=s.split('>'); return implies(F,l,r)
out=[]
# FD-derivation questions: (n, F, options)
D={27:('HK>IZ K>Y Y>H',['HY>IZ','KZ>HI','HK>YH','K>H']),
   54:('HI>D D>P',['H>P']),56:('BQ>L L>H',['B>H']),
   85:('AB>E AG>I BE>I E>G GI>H',['AB>GH','A>G','B>I','A>I']),
   87:('BK>QO K>A A>B',['K>AQO','B>KQO','A>QO','K>B']),
   234:('K>G K>B BH>Z BH>C G>Z',['K>Z','BH>ZC','KH>C','G>BH']),
   244:('ES>JN S>W W>E',['SJ>WN','S>N','ES>E','EW>JN']),
   245:('FB>KI B>C C>F',['FC>KI','B>I','BK>CI','FB>F']),
   247:('IQ>NH Q>C C>I',['QN>CH','IC>NH','IQ>I','Q>H'])}
for n,(f,o) in D.items(): F=P(f); print(n,'suy ra được:',[ (i+1,imp(F,s)) for i,s in enumerate(o)])
C={41:('QICEB','Q>EB E>IC QC>I','IEB'),42:('QKJUH','Q>UH U>KJ QJ>K','QU'),43:('VSJAEDN','VS>DN E>VSJ JD>AN ANJ>D VNS>E','VS'),
   89:('IVHPOFM','IV>FM O>IVH HF>PM HPM>F IVM>O','IV'),90:('JFZG','JF>ZG FZ>JG','JF'),94:('WBFKA','WB>F FK>A F>W A>K','WBA'),
   224:('TVXPK','TV>X XP>K X>T K>P','TVK'),240:('BFDHI','B>HI H>FD BD>F','BH'),242:('CAMIZ','C>IZ I>AM CM>A','AIZ')}
for n,(R,f,X) in C.items(): print(n,'bao đóng',X,'=',cl(X,P(f)))
K={44:('UBQTA','U>BQ QT>A UQ>A B>T A>UB'),55:('ZQANC','ZQ>ANC Z>C'),91:('NWRBC','N>W W>R N>B C>N B>C'),
   92:('PGIFO','P>G G>I GI>P P>F O>P F>O'),225:('IANGX','IA>NGX I>X'),228:('BCVKM','B>C CV>M MK>B'),
   241:('BPVLH','B>P P>V PV>B B>L H>B L>H'),249:('SGFYN','S>G G>F GF>S S>Y S>N N>S')}
for n,(R,f) in K.items(): print(n,'khóa',[''.join(sorted(k)) for k in keys(R,P(f))])
N={77:('ABCD','AB>C B>D BC>A'),78:('ABCD','AB>C D>B C>ABD'),80:('ABCDEG','A>BC C>DE E>G'),81:('ABCDEGH','A>BC D>E H>G'),
   82:('ABCDEGH','C>AB D>E B>G'),83:('ABCDEI','ACD>EBI CE>AD'),84:('CSZ','CS>Z Z>C'),226:('ABCD','A>BC B>D'),227:('ABCD','A>BCD'),
   235:('KOUFT','K>FT F>OU KU>O'),237:('ABCD','AB>C D>B C>ABD'),238:('ABCDEH','A>E C>D E>DH'),239:('ABCDEI','ACD>EBI CE>AD'),
   243:('CFOAK','C>AK A>FO CO>F'),246:('GMVNHP','G>MNHP M>V NHP>M'),248:('NGPM','NGP>M M>P'),40:('POC','P>O P>C C>O'),98:('ABC','A>B A>C B>C')}
for n,(R,f) in N.items(): print(n,'dạng chuẩn',nf(R,P(f)))
# 229 decomposition
F=P('A>D AE>H DF>BC E>C H>E')
for sub in ['AD','EC','ABEFH']:
    G=proj(F,S(sub)); G=[(''.join(sorted(l)),''.join(sorted(r))) for l,r in G]
    print(229,sub,nf(sub,G),G)
# redundant FDs
R={79:'AB>CD B>C C>D',86:'A>BC B>D AB>D',231:'A>BC A>C B>C',233:'E>J EQ>C QJ>G J>C',88:'E>C E>D D>C ED>C'}
for n,f in R.items():
    F=P(f); print(n,'dư thừa:',[f.split()[i] for i in range(len(F)) if implies(F[:i]+F[i+1:],*F[i])])
