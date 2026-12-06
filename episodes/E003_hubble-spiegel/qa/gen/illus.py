import json
W='white'; I='ice'; R='red'
def P(d,c,w=5,at=None,dur=0.8,dashed=False,grow=True): return {'tag':'path','d':d,'color':c,'width':w,'at':at,'dur':dur,'dashed':dashed,'grow':grow}
def L(x1,y1,x2,y2,c,w=4,at=None,dur=0.6,dashed=False): return {'tag':'line','x1':x1,'y1':y1,'x2':x2,'y2':y2,'color':c,'width':w,'at':at,'dur':dur,'dashed':dashed,'grow':True}
def C(x,y,r,c,at,w=4,fill=None,dur=0.6): d={'tag':'circle','x':x,'y':y,'r':r,'color':c,'width':w,'at':at,'dur':dur}; d.update({'fill':fill} if fill else {}); return d
def Rc(x,y,w,h,c,at,width=4,fill=None,dur=0.6): d={'tag':'rect','x':x,'y':y,'w':w,'h':h,'color':c,'width':width,'at':at,'dur':dur}; d.update({'fill':fill} if fill else {}); return d
def T(x,y,t,c,at,size=60,anchor='middle',font='sans'): return {'tag':'text','x':x,'y':y,'text':t,'color':c,'size':size,'at':at,'dur':0.6,'anchor':anchor,'font':font}
X={}
X['ch00_3']={'year':1993,'depth':True,'max':11.8,'reason':'Kein Film/Foto zeigt den Schleiffehler (2,2 µm) oder das Messgerät von 1981; schematische Tiefen-Darstellung (Sa bàn) von Spiegelquerschnitt und Messgerät, klar als Grafik erkennbar (facts F01, F02).',
 'illus':{'method':'a','camera':{'from':{'s':1.35,'tilt':16,'x':-60,'y':-30},'to':{'s':1.1,'tilt':9,'x':0,'y':0}},'items':[
  P('M520,300 Q960,560 1400,300',W,7,'ch00_3:Gemacht',1.2),
  P('M1250,372 Q1340,330 1400,300',I,5,'ch00_3:Jahre',0.6,dashed=True),
  P('M1250,372 Q1335,350 1400,334',R,6,'ch00_3:Erde',0.6),
  T(1460,345,'2,2 µm',W,'ch00_3:Erde+0.5',58,'start'),
  Rc(840,700,240,90,I,'ch00_3:Messgerät'),
  C(960,745,26,W,'ch00_3:Linse'),
  L(960,745,1010,745,R,6,'ch00_3:Millimeter',0.5),
  T(960,860,'1,3 mm',R,'ch00_3:Millimeter+0.3',52)]}}
X['ch01_6']={'year':1990,'max':14.7,'reason':'Strahlengang der sphärischen Aberration ist nicht filmbar; schematische Zeichnung (Spiegel, Strahlen aus Mitte und Rand, zwei Brennpunkte, Lichthof) nach facts F01, F13.',
 'illus':{'method':'a','camera':{'from':{'s':1.12,'tilt':6,'x':0,'y':0},'to':{'s':1.0,'tilt':3,'x':0,'y':0}},'items':[
  P('M1560,220 Q1400,540 1560,860',W,8,'ch01_6:Bei',1.0),
  L(200,470,1478,470,I,3,'ch01_6:Licht',0.6), L(200,610,1478,610,I,3,'ch01_6:Licht',0.6),
  L(1478,470,700,540,I,3,'ch01_6:Mitte',0.7), L(1478,610,700,540,I,3,'ch01_6:Mitte',0.7),
  L(200,280,1540,280,R,3,'ch01_6:Rand',0.6), L(200,800,1540,800,R,3,'ch01_6:Rand',0.6),
  L(1540,280,860,540,R,3,'ch01_6:anderen',0.7), L(1540,800,860,540,R,3,'ch01_6:anderen',0.7),
  C(700,540,10,I,'ch01_6:Mitte+0.6',3,'rgba(143,211,255,0.9)'), C(860,540,10,R,'ch01_6:anderen+0.6',3,'rgba(255,90,79,0.9)'),
  T(700,420,'Soll 70 %',I,'ch01_6:70',52), T(860,700,'Ist 15 %',R,'ch01_6:15',52),
  C(780,540,90,W,'ch01_6:Rest',2,'rgba(233,238,245,0.12)'), C(780,540,160,W,'ch01_6:Lichthof',2,'rgba(233,238,245,0.06)')]}}
X['ch02_2']={'year':1990,'max':15.0,'after':'F33 2:00-2:50; F33 9:30-10:20','reason':'Vom Reflective Null Corrector und der abgeplatzten Farbe gibt es keine freie Aufnahme; Ablauf nach dem Allen-Bericht schematisch nachgezeichnet (facts F02, F03).',
 'illus':{'method':'a','camera':{'from':{'s':1.15,'tilt':8,'x':0,'y':0},'to':{'s':1.0,'tilt':4,'x':0,'y':0}},'items':[
  Rc(760,500,820,30,W,'ch02_2:Zusammenbau',4),
  Rc(1560,470,90,90,W,'ch02_2:Messstange',4,'rgba(5,8,15,1)'),
  L(240,515,1580,515,R,4,'ch02_2:Laser',1.0),
  L(1580,515,1680,515,I,3,'ch02_2:Ende',0.5,dashed=True),
  C(1588,500,9,R,'ch02_2:abgeplatzt',3,'rgba(255,90,79,1)'),
  C(520,515,40,I,'ch02_2:Linse',4),
  L(520,600,600,600,R,6,'ch02_2:Linse#2',0.6),
  T(560,680,'1,3 mm',R,'ch02_2:1,3',56),
  Rc(470,400,20,40,W,'ch02_2:Unterlegscheiben',3), Rc(500,400,20,40,W,'ch02_2:Unterlegscheiben+0.2',3), Rc(530,400,20,40,W,'ch02_2:Unterlegscheiben+0.4',3)]}}
X['ch02_5']={'year':1990,'max':13.2,'reason':'Kein freies Foto des Kodak-Ersatzspiegels (Smithsonian-Aufnahmen nicht gemeinfrei); Vergleich als Profilzeichnung (facts F07).',
 'illus':{'method':'a','camera':{'from':{'s':1.08,'tilt':5},'to':{'s':1.0,'tilt':2}},'items':[
  P('M220,420 Q560,640 900,420',W,7,'ch02_5:Bittere',0.9), P('M800,474 Q870,450 900,436',R,6,'ch02_5:Bittere+0.6',0.5),
  T(560,760,'Perkin-Elmer',R,'ch02_5:Bittere+0.8',54),
  P('M1020,420 Q1360,640 1700,420',W,7,'ch02_5:Kodak',0.9), P('M1600,474 Q1660,440 1700,420',I,6,'ch02_5:richtige',0.5),
  T(1360,760,'Kodak',I,'ch02_5:Kodak+0.4',54)]}}
X['ch04_1']={'year':1990,'max':20.0,'after':'F14 2:55-4:45','reason':'Die Rückrechnung des Fehlers aus Sternaufnahmen ist ein Rechenweg ohne Bild; schematisch: unscharfer Stern → Spiegelprofil → gleicher Wert wie das Messgerät (facts F24).',
 'illus':{'method':'a','camera':{'from':{'s':1.1,'tilt':5},'to':{'s':1.0,'tilt':2}},'items':[
  C(400,540,18,W,'ch04_1:Zuerst',3,'rgba(233,238,245,0.9)'), C(400,540,80,W,'ch04_1:Zuerst+0.3',2,'rgba(233,238,245,0.15)'), C(400,540,150,W,'ch04_1:Zuerst+0.6',2,'rgba(233,238,245,0.07)'),
  L(600,540,860,540,I,4,'ch04_1:Sternaufnahmen',0.6),
  P('M900,360 Q1150,560 1400,360',W,6,'ch04_1:zurück',0.8), P('M1320,410 Q1370,390 1400,378',R,6,'ch04_1:zurück+0.5',0.5),
  Rc(1180,760,220,80,I,'ch04_1:Messgerät',4),
  T(1150,300,'2,2 µm',R,'ch04_1:selben',56)]}}
X['ch04_3']={'year':1990,'max':12.0,'after':'F06 36:00-39:00','reason':'Innenaufbau von Hubble mit den achsialen Instrumenten ist nicht filmbar; Schnittzeichnung, die europäische Kamera (FOC, Dornier) markiert (facts F26, F27).',
 'illus':{'method':'a','camera':{'from':{'s':1.12,'tilt':8},'to':{'s':1.0,'tilt':4}},'items':[
  Rc(300,400,1000,280,W,'ch04_3:Instrumente',5),
  P('M1290,410 Q1250,540 1290,670',W,6,'ch04_3:Instrumente+0.3',0.6),
  Rc(1320,410,120,80,W,'ch04_3:schwieriger',3), Rc(1320,500,120,80,R,'ch04_3:Kamera',4), Rc(1320,590,120,80,W,'ch04_3:schwieriger+0.3',3),
  T(1380,760,'FOC · Dornier',R,'ch04_3:Dornier',48),
  L(500,360,500,400,I,4,'ch04_3:Teleskoprohr',0.4), L(500,720,500,680,I,4,'ch04_3:Teleskoprohr',0.4)]}}
X['ch04_4']={'year':1990,'max':23.4,'reason':'Von der Idee unter der Dusche gibt es kein Bild; Zeichnung des verschiebbaren Duschkopfs und des daraus abgeleiteten Klapparm-Prinzips (facts F28, F29).',
 'illus':{'method':'a','camera':{'from':{'s':1.1,'tilt':6},'to':{'s':1.0,'tilt':3}},'items':[
  L(760,220,760,860,W,6,'ch04_4:Dann',1.2),
  Rc(730,700,60,40,I,'ch04_4:Dusche',4),
  Rc(730,330,60,40,I,'ch04_4:hochschieben',4),
  L(790,350,900,300,I,5,'ch04_4:kippen',0.5),
  L(790,350,790,260,I,5,'ch04_4:klappen',0.5),
  L(1200,600,1380,480,W,5,'ch04_4:klappen+1.5',0.6), C(1390,470,18,I,'ch04_4:klappen+1.8',3,'rgba(143,211,255,0.8)'),
  L(1200,600,1380,720,W,5,'ch04_4:klappen+2.1',0.6), C(1390,730,18,I,'ch04_4:klappen+2.4',3,'rgba(143,211,255,0.8)')]}}
X['ch08_2']={'year':2026,'max':14.0,'after':'F26 0:40-1:30','reason':'Größenvergleich der beiden 2,4-Meter-Spiegel als Grafik (facts F49, F53, F54); kein Foto zeigt beide Spiegel nebeneinander.',
 'illus':{'method':'a','camera':{'from':{'s':1.1,'tilt':6},'to':{'s':1.0,'tilt':3}},'items':[
  C(620,520,230,W,'ch08_2:Spiegel',6), C(620,520,40,W,'ch08_2:Spiegel+0.3',3),
  T(620,830,'Hubble 1990',W,'ch08_2:Hubble',52),
  C(1300,520,230,I,'ch08_2:Hubble+0.6',6), C(1300,520,40,I,'ch08_2:Hubble+0.9',3),
  T(1300,830,'Roman 2026',I,'ch08_2:Hubble+0.9',52),
  T(960,530,'2,4 m',W,'ch08_2:NRO',56)]}}
for k,v in X.items():
  for it in v['illus']['items']:
    for kk in [kk for kk,vv in it.items() if vv is None or vv is False]:
      if kk in ('dashed',): it.pop(kk)
json.dump(X,open('/private/tmp/claude-501/illus.json','w'),ensure_ascii=False,indent=1)
print('ok',len(X))
