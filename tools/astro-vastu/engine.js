/* Astronomy engine shared with the 5-minute kundli: sidereal positions (Lahiri), mean node and rising sign. */

/* ============================================================
   ASTRONOMY ENGINE  (pure JS, sidereal / Lahiri)
   ============================================================ */
const D2R=Math.PI/180, R2D=180/Math.PI;
const norm360=x=>((x%360)+360)%360;
const sind=x=>Math.sin(x*D2R), cosd=x=>Math.cos(x*D2R), tand=x=>Math.tan(x*D2R);

function julianDay(y,m,d,hourUT){
  if(m<=2){y-=1;m+=12;}
  const A=Math.floor(y/100), B=2-A+Math.floor(A/4);
  return Math.floor(365.25*(y+4716))+Math.floor(30.6001*(m+1))+d+B-1524.5+hourUT/24;
}
function lahiri(JD){ const t=(JD-2451545.0)/365.25; return 23.853+0.0139552*t; }

function sunLong(T){
  const L0=norm360(280.46646+36000.76983*T+0.0003032*T*T);
  const M=norm360(357.52911+35999.05029*T-0.0001537*T*T);
  const C=(1.914602-0.004817*T-0.000014*T*T)*sind(M)+(0.019993-0.000101*T)*sind(2*M)+0.000289*sind(3*M);
  const omega=125.04-1934.136*T;
  return norm360(L0+C-0.00569-0.00478*sind(omega));
}

// Moon — truncated Meeus (ch.47), tropical equinox-of-date
const MOON_TERMS=[
 [6288774,0,0,1,0],[1274027,2,0,-1,0],[658314,2,0,0,0],[213618,0,0,2,0],
 [-185116,0,1,0,0],[-114332,0,0,0,2],[58793,2,0,-2,0],[57066,2,-1,-1,0],
 [53322,2,0,1,0],[45758,2,-1,0,0],[-40923,0,1,-1,0],[-34720,1,0,0,0],
 [-30383,0,1,1,0],[15327,2,0,-3,0],[-12528,0,0,1,2],[10980,0,0,1,-2],
 [10675,4,0,-1,0],[10034,0,0,3,0],[8548,4,0,-2,0],[-7888,2,1,-1,0],
 [-6766,2,1,0,0],[-5163,1,0,-1,0],[4987,1,1,0,0],[4036,2,-1,1,0],
 [3994,2,0,2,0],[3861,4,0,0,0],[3665,2,0,-2,2],[-2689,0,1,2,0],
 [-2602,2,0,-1,2],[2390,2,-1,-2,0],[-2348,1,0,1,0],[2236,2,-2,0,0],
 [-2120,0,1,-2,0],[-1773,2,0,1,-2],[-1595,2,0,0,2],[1215,4,-1,-1,0],
 [-1110,0,0,2,2],[-892,3,0,-1,0],[-810,2,1,1,0],[759,4,-1,-2,0]
];
function moonLong(T){
  const Lp=norm360(218.3164477+481267.88123421*T-0.0015786*T*T+T*T*T/538841-T*T*T*T/65194000);
  const D=norm360(297.8501921+445267.1114034*T-0.0018819*T*T+T*T*T/545868-T*T*T*T/113065000);
  const M=norm360(357.5291092+35999.0502909*T-0.0001536*T*T+T*T*T/24490000);
  const Mp=norm360(134.9633964+477198.8675055*T+0.0087414*T*T+T*T*T/69699-T*T*T*T/14712000);
  const F=norm360(93.2720950+483202.0175233*T-0.0036539*T*T-T*T*T/3526000+T*T*T*T/863310000);
  const A1=norm360(119.75+131.849*T), A2=norm360(53.09+479264.290*T);
  const E=1-0.002516*T-0.0000074*T*T;
  let s=0;
  for(const t of MOON_TERMS){
    let f=Math.pow(E,Math.abs(t[2]));
    s+=t[0]*f*sind(t[1]*D+t[2]*M+t[3]*Mp+t[4]*F);
  }
  s+=3958*sind(A1)+1962*sind(Lp-F)+318*sind(A2);
  return norm360(Lp+s/1e6);
}

function meanNode(T){ // Rahu (mean ascending node), tropical
  return norm360(125.0445479-1934.1362891*T+0.0020754*T*T+T*T*T/467441-T*T*T*T/60616000);
}

// Planets — JPL Keplerian elements (1800–2050), per century from J2000
const EL={
 Mercury:[0.38709927,0.00000037,0.20563593,0.00001906,7.00497902,-0.00594749,252.25032350,149472.67411175,77.45779628,0.16047689,48.33076593,-0.12534081],
 Venus:[0.72333566,0.00000390,0.00677672,-0.00004107,3.39467605,-0.00078890,181.97909950,58517.81538729,131.60246718,0.00268329,76.67984255,-0.27769418],
 Earth:[1.00000261,0.00000562,0.01671123,-0.00004392,-0.00001531,-0.01294668,100.46457166,35999.37244981,102.93768193,0.32327364,0.0,0.0],
 Mars:[1.52371034,0.00001847,0.09339410,0.00007882,1.84969142,-0.00813131,-4.55343205,19140.30268499,-23.94362959,0.44441088,49.55953891,-0.29257343],
 Jupiter:[5.20288700,-0.00011607,0.04838624,-0.00013253,1.30439695,-0.00183714,34.39644051,3034.74612775,14.72847983,0.21252668,100.47390909,0.20469106],
 Saturn:[9.53667594,-0.00125060,0.05386179,-0.00050991,2.48599187,0.00193609,49.95424423,1222.49362201,92.59887831,-0.41897216,113.66242448,-0.28867794]
};
function kepler(M,e){let E=M;for(let i=0;i<8;i++)E=E-(E-e*Math.sin(E)-M)/(1-e*Math.cos(E));return E;}
function helio(p,T){
  const e0=EL[p];
  const a=e0[0]+e0[1]*T, e=e0[2]+e0[3]*T, I=e0[4]+e0[5]*T,
        L=e0[6]+e0[7]*T, wbar=e0[8]+e0[9]*T, O=e0[10]+e0[11]*T;
  let M=((L-wbar)%360+540)%360-180;
  const E=kepler(M*D2R,e);
  const xp=a*(Math.cos(E)-e), yp=a*Math.sqrt(1-e*e)*Math.sin(E);
  const w=(wbar-O)*D2R, Or=O*D2R, Ir=I*D2R;
  const cw=Math.cos(w),sw=Math.sin(w),cO=Math.cos(Or),sO=Math.sin(Or),cI=Math.cos(Ir),sI=Math.sin(Ir);
  return {
    x:(cw*cO-sw*sO*cI)*xp+(-sw*cO-cw*sO*cI)*yp,
    y:(cw*sO+sw*cO*cI)*xp+(-sw*sO+cw*cO*cI)*yp,
    z:(sw*sI)*xp+(cw*sI)*yp
  };
}
function planetLong(p,T){
  const pl=helio(p,T), ea=helio('Earth',T);
  const gx=pl.x-ea.x, gy=pl.y-ea.y;
  const prec=(5028.796195*T+1.1054348*T*T)/3600;
  return norm360(Math.atan2(gy,gx)*R2D+prec);
}

function ascendant(JD,T,latDeg,lonEast){
  const gmst=norm360(280.46061837+360.98564736629*(JD-2451545.0)+0.000387933*T*T-T*T*T/38710000);
  const ramc=norm360(gmst+lonEast)*D2R;
  const eps=(23.4392911-0.0130042*T-0.00000016*T*T+0.000000504*T*T*T)*D2R;
  const lat=latDeg*D2R;
  let asc=Math.atan2(Math.cos(ramc), -(Math.sin(ramc)*Math.cos(eps)+Math.tan(lat)*Math.sin(eps)));
  return norm360(asc*R2D);
}

