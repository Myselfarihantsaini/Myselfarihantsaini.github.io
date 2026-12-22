# Sample chart engine for the sample report files. Swiss Ephemeris (Moshier), Lahiri, mean node, whole-sign houses, Placidus cusps for KP.
import swisseph as swe, datetime as dt
swe.set_sid_mode(swe.SIDM_LAHIRI)
F = swe.FLG_MOSEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED
SIGN = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
LORD = ['Mars','Venus','Mercury','Moon','Sun','Mercury','Venus','Mars','Jupiter','Saturn','Saturn','Jupiter']
NAK = ['Ashwini','Bharani','Krittika','Rohini','Mrigashira','Ardra','Punarvasu','Pushya','Ashlesha','Magha','Purva Phalguni','Uttara Phalguni','Hasta','Chitra','Swati','Vishakha','Anuradha','Jyeshtha','Mula','Purva Ashadha','Uttara Ashadha','Shravana','Dhanishta','Shatabhisha','Purva Bhadrapada','Uttara Bhadrapada','Revati']
DL = ['Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury']; DY = [7,20,6,10,7,18,16,19,17]
P = [('Sun',swe.SUN),('Moon',swe.MOON),('Mars',swe.MARS),('Mercury',swe.MERCURY),('Jupiter',swe.JUPITER),('Venus',swe.VENUS),('Saturn',swe.SATURN),('Rahu',swe.MEAN_NODE)]
NS = 360/27
def jd(d): return swe.julday(d.year,d.month,d.day,d.hour+d.minute/60+d.second/3600)   # d in UT
def planets(j):
    out={}
    for n,i in P:
        x=swe.calc_ut(j,i,F)[0]; out[n]=(x[0]%360, x[3]<0)
    out['Ketu']=((out['Rahu'][0]+180)%360, True); out['Rahu']=(out['Rahu'][0],True)
    return out
def asc_cusps(j,lat,lon):
    c,a=swe.houses_ex(j,lat,lon,b'P',swe.FLG_SIDEREAL); return a[0]%360, [x%360 for x in c[:12]]
def deg(l): d=l%30; return "%d°%02d'"%(int(d),int((d%1)*60))
def nak(l): return "%s, pada %d"%(NAK[int(l//NS)], int((l%NS)//(NS/4))+1)
def star(l): return DL[int(l//NS)%9]
def sub(l):
    n=int(l//NS); pos=(l%NS)/NS*120; i=n%9; acc=0
    for k in range(9):
        y=DY[(i+k)%9]
        if pos<acc+y: return DL[(i+k)%9]
        acc+=y
    return DL[i]
def d9(l): return int(l//(30/9))%12
def d10(l):
    s=int(l//30); p=int((l%30)//3); return (s+p)%12 if s%2==0 else (s+8+p)%12
def vim(moon,birth,levels=2):
    n=int(moon//NS); i=n%9; left=1-(moon%NS)/NS; out=[]; t=birth-dt.timedelta(days=DY[i]*365.25*(1-left))
    for k in range(9):
        md=DL[(i+k)%9]; yrs=DY[(i+k)%9]; ms=t
        for a in range(9):
            ad=DL[(i+k+a)%9]; span=yrs*DY[(i+k+a)%9]/120*365.25; out.append((md,ad,t,t+dt.timedelta(days=span))); t+=dt.timedelta(days=span)
    return out
