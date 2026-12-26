"""Troca os nomes dos personagens do AA4 pelos nomes em portugues nos textos traduzidos. Rodar uma vez."""
import re,collections
from pathlib import Path
B=Path(__file__).resolve().parent.parent
R=[('Olga Orly','Olga Jurova'),('Orly','Jurova'),('Shadi Smith','Umbro Silva'),('Shadi','Umbro'),('Smith','Silva'),
('Guy Eldoon','Guido Nemal'),('ELDOON[\'’]S','NEMAL'),("Eldoon's",'Nemal'),('Eldooooon','Nemaaaaal'),('Eldoons','Nemal'),('Eldoon','Nemal'),('ELDOON','NEMAL'),(r'\bGuy\b','Guido'),
('NOODLE','LÁMEN'),('Wo\\^cky','Ló^ki'),('W-/Wocky','L-/Lóki'),('Wocky','Lóki'),('WOCKY','LÓKI'),
('Winfred','Vito'),('Big Wins','Grande Vito'),(r'\bPlum\b','Amora'),('Alita Tiala','Alita Noivaes'),('Tiala(?!i)','Noivaes'),
('Pal Mer\\^aktis','Errasmo Méd^ici'),('Pal Meraktis','Errasmo Médici'),('Mer\\^aktis','Méd^ici'),('Meraktis','Médici'),('MERAKTIS','MÉDICI'),(r'\bPal\b','Errasmo'),
('Stickler','Certini'),('Romein','Romano'),('LeTouse','D\'Alfacce'),(r'Crescend\b','Crescendo'),('Hickfield','Trambicci'),
('Misham','Falsetti'),('MISHAM','FALSETTI'),(r'\bDrew\b','Trácio'),(r'\bSpark\b','Clarêncio'),('Brushel','Escovani'),('BRUSHEL','ESCOVANI')]
c=collections.Counter()
for d in('gs4','msg'):
    for f in sorted((B/'traducao'/d).glob('*.txt')):
        if d=='msg' and f.name[:4] in('gs5_','gs6_'): continue
        b=f.read_bytes(); t=b.decode('utf-8'); n=t
        for a,x in R:
            n,k=re.subn(a,x,n); c[a]+=k
        if n!=t: f.write_bytes(n.encode('utf-8')); 
        if n!=t and d=='msg': print(f.name)
print(c)
