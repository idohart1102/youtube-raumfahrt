import json
exec(open('/private/tmp/claude-501/spec2.py').read().replace("json.dump(S,open('/private/tmp/claude-501/spec2.json','w'),ensure_ascii=False)\nprint(len(S))",""))
W='white'; I='ice'; R='red'
def T(x,y,t,c,at,size=60): return {'tag':'text','x':x,'y':y,'text':t,'color':c,'size':size,'at':at,'dur':0.6,'anchor':'middle','font':'sans'}
def Rc(x,y,w,h,c,at): return {'tag':'rect','x':x,'y':y,'w':w,'h':h,'color':c,'width':5,'at':at,'dur':0.6}
def P(d,c,at,w=5): return {'tag':'path','d':d,'color':c,'width':w,'at':at,'dur':0.8,'grow':True}
def ILL(items, reason, year=1990, tilt=(6,3)):
    return {'kind':'illus','year':year,'illus':{'method':'a','camera':{'from':{'s':1.08,'tilt':tilt[0]},'to':{'s':1.0,'tilt':tilt[1]}},'items':items},'illus_reason':reason}
quote=ILL([T(960,520,'„Techno-Truthahn“',W,'ch03_1:Eine',110), T(960,640,'US-Senatorin 1990',I,'ch03_1:nennt',48)],
  'Zitat einer Senatorin 1990 (facts F20); kein freies Bild der Äußerung, daher als Zitatkarte.')
film=ILL([Rc(260,380,400,300,W,'ch03_1:Bild'), P('M330,540 L590,500 L590,560 L330,580 Z',W,'ch03_1:Bild+0.2',4), T(460,760,'Hubble',W,'ch03_1:Hubble#2',46),
         Rc(760,380,400,300,W,'ch03_1:Titanic'), P('M800,580 L1120,580 L1080,620 L840,620 Z M880,580 L880,520 M960,580 L960,510 M1040,580 L1040,520',W,'ch03_1:Titanic+0.1',4), T(960,760,'Titanic',W,'ch03_1:Titanic+0.2',46),
         Rc(1260,380,400,300,W,'ch03_1:Hindenburg'), P('M1300,530 Q1460,450 1620,530 Q1460,610 1300,530 Z',W,'ch03_1:Hindenburg+0.1',4), T(1460,760,'Hindenburg',W,'ch03_1:Hindenburg+0.2',46)],
  'Szene aus dem Kinofilm (urheberrechtlich geschützt, nicht verwendbar); schematische Galerie-Wand mit drei Rahmen (facts F21).')
kom=ILL([T(960,500,'„nie überprüft“',W,'ch02_4:Die',100), T(960,620,'Allen-Bericht 1990',I,'ch02_4:Kommission',48)],
  'Kernsatz des Allen-Berichts (facts F04) als Zitatkarte; vom Bericht gibt es kein Filmmaterial.')
kodak=ILL([P('M660,420 Q960,600 1260,420',W,'ch07_4:Genau',7), P('M1160,474 Q1220,440 1260,420',I,'ch07_4:Spiegel',6), T(960,720,'Kodak',I,'ch07_4:Spiegel+0.3',54)],
  'Kein freies Foto des Kodak-Ersatzspiegels; Rückgriff auf die Profilzeichnung (facts F07).', year=1994)
callback=ILL([P('M520,300 Q960,560 1400,300',W,'ch08_3:Wegen',7), P('M1250,372 Q1335,350 1400,334',R,'ch08_3:Farbe',6), T(1460,345,'2,2 µm',W,'ch08_3:2,2',58)],
  'Rückgriff auf den Schleiffehler (facts F01) als Schlussbild; kein Film zeigt ihn.', year=1993)
S['ch00_3'][0]=['ch00_3','F33',621.5]
S['ch01_1'][5]=['ch01_1:Seit','F06','21:00-24:00|36:00-39:00']
S['ch01_2']=[['ch01_2','F06','8:50-9:50'],['ch01_2:Bei','F21',None,{'anchor':{'x':0.5,'y':0.35}}]]
S['ch01_3'][0]=['ch01_3','F33',127.2]
S['ch01_5']=[['ch01_5','F14',46.3],['ch01_5:Die','F14',206.5],['ch01_5:Sie','F14',147.3],['ch01_5:Um','F14',100.7],['ch01_5:Man','F14',182.9],['ch01_5:Hubble-Programmleiter','F14',108.4]]
S['ch02_3']=[['ch02_3','F23',None,{'motion':'none','anchor':{'x':0.5,'y':0.0}}],['ch02_3:Das','F33',629.4]]
S['ch02_4']=[['ch02_4','F40',32.6],['ch02_4:Doch','F14',214.4],['ch02_4:Die','ILLUS',None,kom]]
S['ch03_1']=[['ch03_1','F06',2211.85,{'stand_in':'Hubble im Orbit 1990 als allgemeines Bild, nicht die Reaktion selbst'}],['ch03_1:Projekt','F06','21:00-24:00|36:00-39:00',{'stand_in':'Hubble im Orbit 1990 als allgemeines Bild'}],['ch03_1:Eine','ILLUS',None,quote],['ch03_1:Komiker','F06',1562.57,{'stand_in':'Kontrollraum 1990, allgemeines Bild'}],['ch03_1:Und','ILLUS',None,film]]
S['ch03_2'][3]=['ch03_2:Astronomen','F06',1940.5]
S['ch04_3'][1]=['ch04_3:Teleskoprohr','F06',1345.8]
S['ch04_6']=[['ch04_6','F13',790.6],['ch04_6:Und','F13',852.3],['ch04_6:trainieren','F13',459.9],['ch04_6:In','F13',509.6],['ch04_6:Hunderte','F13','12:35-15:25']]
S['ch05_1']=[['ch05_1','F12',482.9],['ch05_1:Am','F12',496.5],['ch05_1:klappt','F12',1512.1],['ch05_1:Mission','F12',1519.2]]
S['ch05_3']=[['ch05_3','F15',400.3],['ch05_3:Covey','F15',363.4],['ch05_3:Dann','F15',1339.1],['ch05_3:Elf','F15',753.1],['ch05_3:Covey#2','F15',340.5]]
S['ch06_5'][5]=['ch06_5:Am#2','F16',63.8]
S['ch07_2']=[['ch07_2','F08',555.1],['ch07_2:Nebeneinander-0.30','F20',None,{'caption':'Galaxie M100 vor und nach der Reparatur, 1993','motion':'in'}]]
S['ch07_4'][0]=['ch07_4','F35',863.1,{'stand_in':'Hubble nach der Reparatur, Dezember 1993'}]
S['ch07_4'][3]=['ch07_4:Spätere','F35',1663.9,{'stand_in':'Hubble nach der Reparatur, Dezember 1993'}]
S['ch07_4'][5]=['ch07_4:Genau','ILLUS',None,kodak]
S['ch08_1']=[['ch08_1','F26',7.1],['ch08_1:August','F25',0.2],['ch08_1:In','F26','0:40-1:30',{'stand_in':'Roman vor dem Start 2026; die ersten Bilder erscheinen erst am 7.12.2026'}],['ch08_1:Es','F26','0:40-1:30'],['ch08_1:Benannt','F22',None]]
S['ch08_2'][3]=['ch08_2:Dorthin','F28',8.1]
S['ch08_3']=[['ch08_3','F26','0:20-1:30'],['ch08_3:Die','F35',1585.3],['ch08_3:Wegen','ILLUS',None,callback]]
S['ch01_2']=[['ch01_2','F41',121.3],['ch01_2:Bei','F21',None,{'anchor':{'x':0.5,'y':0.35}}],['ch01_2:Ihren','F06','21:00-24:00|36:00-39:00']]
S['ch02_1'][-1]=['ch02_1:Ist','F41',223.3]
S['ch02_2'][0]=['ch02_2','F41',235.95]
S['ch02_3']=[['ch02_3','F40',13.1],['ch02_3:Das','F41',246.3]]
S['ch02_4']=[['ch02_4','F40',32.6],['ch02_4:Doch','F14',214.4],['ch02_4:Die','F33',605.8]]
S['ch07_2']=[['ch07_2','F08',555.1],['ch07_2:Nebeneinander-0.30','F20',None,{'caption':'Galaxie M100 vor und nach der Reparatur, 1993','motion':'in'}],['ch07_2:Rechts','F07',64.8]]
S['ch08_2']=[S['ch08_2'][0],['ch08_2:Er','F37',91.25],['ch08_2:Er+1.80','F37',96.75],['ch08_2:Er+4.50','F26','0:20-1:30']]+S['ch08_2'][1:]

SI=lambda t:{'stand_in':t}
S['ch00_1'][1]=['ch00_1:Eine-0.55','F05',164.1]
S['ch00_1'][2]=['ch00_1:hält','F05',174.3]
S['ch01_2'][0]=['ch01_2','F41',121.3,SI('Erdgebundenes Teleskop als Bild für die alte Idee')]
# ch01_6: Balken statt Beschriftung an den Brennpunkten
il=illus('ch01_6','Licht vom Spiegelrand trifft neben dem Brennpunkt der Mitte')
il['illus']['items']=[x for x in il['illus']['items'] if x.get('tag')!='text']+[
 {'tag':'rect','x':200,'y':880,'w':700,'h':34,'color':'ice','width':0,'fill':'rgba(143,211,255,0.85)','at':'ch01_6:70','dur':0.8},
 {'tag':'text','x':200,'y':860,'text':'geplant 70 %','color':'ice','size':44,'at':'ch01_6:70','dur':0.6,'anchor':'start','font':'sans'},
 {'tag':'rect','x':200,'y':980,'w':150,'h':34,'color':'red','width':0,'fill':'rgba(255,90,79,0.9)','at':'ch01_6:15','dur':0.8},
 {'tag':'text','x':200,'y':960,'text':'erreicht 15 %','color':'red','size':44,'at':'ch01_6:15','dur':0.6,'anchor':'start','font':'sans'}]
S['ch01_6'][0]=['ch01_6','ILLUS',None,il]
S['ch02_3']=[S['ch02_3'][0],['ch02_3:Das','F40',23.5,SI('Teleskopstruktur 1983, nicht das Messgerät')],['ch02_3:falsch','F40',21.5,SI('Arbeit am Teleskop 1983')]]
S['ch02_4']=[['ch02_4','F41',215.1],['ch02_4:Andere','F40',18.0,SI('Arbeit an Teleskopteilen 1983, nicht die Prüfgeräte')],['ch02_4:damals','F41',219.2],
             ['ch02_4:Doch','F40',28.1,SI('Teleskopstruktur 1983')],['ch02_4:und','F41',229.6,SI('Hauptspiegel im Reinraum')],['ch02_4:Die#2','F33',605.8,SI('Baugruppe 1981, nicht das Prüfgerät')]]
S['ch03_2'][2]=['ch03_2:Kreiselgeräte','F13',1260.1,SI('NASA-Animation 1993 zum Austausch der Kreiselgeräte')]
S['ch03_2'][3]=['ch03_2:Astronomen','F07',98.9,SI('Astronomen am Bildschirm, STScI 1993')]
S['ch03_2'][4]=['ch03_2:Bei','F07',146.7,SI('STScI 1993')]
S['ch03_2'][5]=['ch03_2:Aber','F07',135.2,SI('STScI 1993')]
S['ch03_2'][6]=['ch03_2:Ein','F06','21:00-24:00|36:00-39:00',SI('Hubble im Orbit, April 1990')]
S['ch05_1'][0]=['ch05_1','F12',482.9,SI('Startrampe in der Nacht zum 2. Dezember 1993')]
S['ch07_4'][3]=['ch07_4:Spätere','F27',0.2,SI('Animation des Hubble-Teleskops (NASA 2026)')]
S['ch08_1'][2]=['ch08_1:In','F26','0:40-1:30',SI('Roman vor dem Start 2026; die ersten Bilder erscheinen am 7.12.2026')]
il8=illus('ch08_2')
for x in il8['illus']['items']:
    if str(x.get('at','')).startswith('ch08_2:Hubble+'): x['at']=x['at'].replace('ch08_2:Hubble+0.6','ch08_2:Spiegel+0.6').replace('ch08_2:Hubble+0.9','ch08_2:Spiegel+0.9')
S['ch08_2'][0]=['ch08_2','ILLUS',None,il8]
for i,it in enumerate(S['ch08_2']):
    if it[0]=='ch08_2:Er+4.50': S['ch08_2'][i]=it[:3]+[SI('Roman 2026, nicht die Übergabe 2012')]
    if it[0]=='ch08_2:Testkammern': S['ch08_2'][i]=['ch08_2:Testkammern','F37',79.3]

json.dump(S,open('/private/tmp/claude-501/spec4.json','w'),ensure_ascii=False)
print(len(S))
