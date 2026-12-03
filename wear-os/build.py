#!/usr/bin/env python3
"""Builds SolarSync as a resource-only Watch Face Format APK. Run: python3 build.py"""
import math,os,subprocess,shutil,runpy
from PIL import Image,ImageDraw
from suncalc import expression
from cities import CITIES,DAY_FIRST,DEFAULT
R=os.path.dirname(os.path.abspath(__file__));B=R+'/out'
SDK=os.environ.get('ANDROID_HOME',os.path.expanduser('~/Android/Sdk'))
TOOLS=os.environ.get('BUILD_TOOLS',SDK+'/build-tools/35.0.0')
JAR=os.environ.get('ANDROID_JAR',SDK+'/platforms/android-35/android.jar')
KEYSTORE=os.environ.get('SOLARSYNC_KEYSTORE')   # release keystore (key alias: SOLARSYNC_KEY_ALIAS, default solarsync); unset = local debug key
PKG=os.environ.get('SOLARSYNC_PKG','io.github.rhowell7.solarsync')
FAKE=os.environ.get('SOLARSYNC_FAKE','')        # testing only: "[WEATHER.CONDITION]=9;[MONTH]=12"
shutil.rmtree(B,ignore_errors=True)
for d in('drawable-nodpi','raw','xml','values'):os.makedirs(f'{B}/res/{d}')
def save(im,n):im.resize((im.width//4,im.height//4),Image.LANCZOS).save(f'{B}/res/drawable-nodpi/{n}.png')
N=32
DATE=('[MONTH]','[DAY]')
for k in range(N):                                   # moon: exact terminator, northern hemisphere
    S=64*4;im=Image.new('RGBA',(S,S));px=im.load();r=S/2-4;c=math.cos(2*math.pi*k/N)
    for y in range(S):
        for x in range(S):
            X,Y=x-S/2+.5,y-S/2+.5
            if X*X+Y*Y<=r*r:
                w=math.sqrt(r*r-Y*Y);lit=X>c*w if k<=N/2 else X<-c*w
                px[x,y]=(227,216,158,255) if lit else (38,38,32,255)
    save(im,f'moon_{k}')
W=(255,255,255,255)
def icon(n):
    im=Image.new('RGBA',(192,192));d=ImageDraw.Draw(im)
    def cloud(dx=0,dy=0):
        for b in((20,70,90,140),(55,35,130,115),(100,65,172,140)):d.ellipse((b[0]+dx,b[1]+dy,b[2]+dx,b[3]+dy),fill=W)
        d.rectangle((55+dx,95+dy,137+dx,139+dy),fill=W)
    def sun(x,y,r):
        d.ellipse((x-r,y-r,x+r,y+r),fill=W)
        for a in range(0,360,45):
            q=math.radians(a);d.line((x+math.cos(q)*r*1.3,y+math.sin(q)*r*1.3,x+math.cos(q)*r*1.75,y+math.sin(q)*r*1.75),fill=W,width=10)
    if n=='sun':sun(96,96,48)
    elif n=='moonclear':d.ellipse((40,30,152,142),fill=W);d.ellipse((75,15,175,115),fill=(0,0,0,0))
    elif n=='partly':sun(125,60,30);cloud(0,25)
    elif n=='fog':[d.line((30,y,162,y),fill=W,width=14) for y in(60,95,130)]
    elif n=='wind':[d.line((25,y,e,y),fill=W,width=14) for y,e in((60,130),(95,165),(130,110))]
    else:
        cloud(0,-10)
        if n=='rain':[d.line((x,140,x-12,175),fill=W,width=10) for x in(65,100,135)]
        if n=='snow':[d.ellipse((x-9,150,x+9,168),fill=W) for x in(60,96,132)]
        if n=='storm':d.polygon([(100,125),(75,160),(95,160),(82,190),(125,148),(103,148),(118,125)],fill=W)
    save(im,'wx_'+n)
for n in('sun','moonclear','partly','cloud','fog','wind','rain','snow','storm'):icon(n)
im=Image.new('RGBA',(160,160));d=ImageDraw.Draw(im)
for x,y in((40,50),(95,20)):d.ellipse((x,y,x+38,y+62),fill=W);d.ellipse((x+7,y+72,x+33,y+100),fill=W)
save(im,'steps')
im=Image.new('RGBA',(160,160));d=ImageDraw.Draw(im);d.ellipse((20,25,84,89),fill=W);d.ellipse((76,25,140,89),fill=W);d.polygon([(24,72),(136,72),(80,142)],fill=W);save(im,'heart')

im=Image.new('RGBA',(160,160));d=ImageDraw.Draw(im);d.rectangle((56,4,104,156),fill=W);d.ellipse((24,24,136,136),fill=W);d.ellipse((44,44,116,116),fill=(0,0,0,0));save(im,'ic_watch')
im=Image.new('RGBA',(160,160));d=ImageDraw.Draw(im);d.rounded_rectangle((36,4,124,156),16,fill=W);d.rectangle((50,26,110,122),fill=(0,0,0,0));d.ellipse((72,130,88,146),fill=(0,0,0,0));save(im,'ic_phone')
def text(x,y,w,h,size,tpl,params=(),align='START',weight='BOLD',color='#FFFFFFFF'):
    ps=''.join(f'<Parameter expression="{p}"/>' for p in params)
    body=f'<Template>{tpl}{ps}</Template>' if params else tpl
    return f'<PartText x="{x}" y="{y}" width="{w}" height="{h}"><Text align="{align}"><Font family="SYNC_TO_DEVICE" size="{size}" weight="{weight}" color="{color}">{body}</Font></Text></PartText>\n'
DAY,DIM,WXC,STC,HRC=('[CONFIGURATION.theme.%d]'%i for i in range(5))
# Hidden on the always-on screen, which shows most of the day: lit pixels there cost the most battery.
AOFF='<Variant mode="AMBIENT" target="alpha" value="0"/>'
def ring(x,y,d,col,t=8):return f'<PartDraw x="{x}" y="{y}" width="{d}" height="{d}">{AOFF}<Ellipse x="{t/2}" y="{t/2}" width="{d-t}" height="{d-t}"><Stroke color="{col}" thickness="{t}"/></Ellipse></PartDraw>\n'
def img(x,y,w,n,ambient=True):return f'<PartImage x="{x}" y="{y}" width="{w}" height="{w}">{"" if ambient else AOFF}<Image resource="{n}"/></PartImage>\n'
def rect(x,y,w,h):return f'<PartDraw x="{x}" y="{y}" width="{w}" height="{h}"><Rectangle x="0" y="0" width="{w}" height="{h}"><Fill color="{STC}"/></Rectangle></PartDraw>\n'
def cond(cases,default):
    return '<Condition><Expressions>'+''.join(f'<Expression name="c{i}"><![CDATA[{e}]]></Expression>' for i,(e,_) in enumerate(cases))+'</Expressions>'+''.join(f'<Compare expression="c{i}">{b}</Compare>' for i,(_,b) in enumerate(cases))+f'<Default>{default}</Default></Condition>\n'
def place(cid,name,region,lat,lon,std,zone):
    a,b=(expression(lat,lon,std,w,6 if lat>50 else 4) for w in(0,1))
    o='<PartDraw x="0" y="0" width="450" height="450">'+AOFF+'<Arc centerX="225" centerY="225" width="420" height="420" startAngle="0" endAngle="360"><Stroke color="%s" thickness="11"/></Arc></PartDraw>'%DIM
    o+=f'<PartDraw x="0" y="0" width="450" height="450">{AOFF}<Arc centerX="225" centerY="225" width="420" height="420" startAngle="290" endAngle="420" direction="CLOCKWISE"><Transform target="startAngle" value="180+{a}*0.25"/><Transform target="endAngle" value="180+{b}*0.25"/><Stroke color="{DAY}" thickness="11"/></Arc></PartDraw>\n'
    def t(y,M):
        h=f'floor({M}/60)';m=f'floor({M}%60)'
        x=lambda tpl,hh:text(206,y,120,32,24,tpl,(hh,m))
        return cond([('[IS_24_HOUR_MODE]',x('%d:%02d',h))],cond([(f'{M}<720',x('%d:%02d am',f'({h}+11)%12+1'))],x('%d:%02d pm',f'({h}+11)%12+1')))
    o+=text(206,255,200,66,58,'%d-%d',DATE[::-1] if region in DAY_FIRST else DATE)
    return o+t(74,a)+t(354,b)+text(206,102,205,44,min(36,int(320/len(name))),name)
def sunicon(n,up):
    im=Image.new('RGBA',(256,256));d=ImageDraw.Draw(im);Y=(247,247,0,255)
    d.pieslice((68,130,188,250),180,360,fill=Y);d.rectangle((16,200,240,220),fill=Y)
    for a in(200,235,305,340):
        q=math.radians(a);d.line((128+78*math.cos(q),190+78*math.sin(q),128+106*math.cos(q),190+106*math.sin(q)),fill=Y,width=16)
    d.rectangle((118,40,138,104),fill=W);t=[(128,8),(84,62),(172,62)] if up else [(128,116),(84,62),(172,62)]
    d.polygon(t,fill=W)
    if not up:d.rectangle((118,8,138,70),fill=W)
    d.rectangle((0,221,256,256),fill=(0,0,0,0));save(im,n)
sunicon('ic_sunrise',True);sunicon('ic_sunset',False)
age='(([DAY_OF_YEAR]+365*([YEAR]-2026)+floor(([YEAR]-2025)/4)+40.612+[HOUR_0_23]/24)%29.530588)'
mk=f'(floor({age}/29.530588*{N}+0.5)%{N})'
moon=cond([(f'{mk}=={k}',img(332,316,50,f'moon_{k}',False)) for k in range(1,N)],img(332,316,50,'moon_0',False))
w='[WEATHER.CONDITION]';wx=lambda n:img(110,88,38,'wx_'+n)
is_=lambda *v:'||'.join(f'{w}=={i}' for i in v)
weather=cond([(f'({is_(1,8)})&&[WEATHER.IS_DAY]',wx('sun')),(is_(1,8),wx('moonclear')),(is_(14),wx('partly')),(is_(3,13),wx('fog')),(is_(15),wx('wind')),(is_(9),wx('storm')),(is_(4,6,12),wx('rain')),(is_(5,7,10,11),wx('snow'))],wx('cloud'))
weather+=cond([('[WEATHER.IS_AVAILABLE]',text(88,124,82,34,30,'%d°',('[WEATHER.TEMPERATURE]',),'CENTER','NORMAL'))],text(88,124,82,34,30,'--',(),'CENTER','NORMAL'))
def comp(t):return f'<Complication type="{t}">'+text(0,0,72,36,28,'%s%%',('[COMPLICATION.TEXT]',),'END')+img(73,9,18,'ic_phone')+'</Complication>'
slot='<ComplicationSlot x="228" y="40" width="91" height="36" slotId="0" displayName="phone_battery" supportedTypes="SHORT_TEXT RANGED_VALUE EMPTY"><DefaultProviderPolicy defaultSystemProvider="EMPTY" defaultSystemProviderType="EMPTY"/><BoundingBox x="0" y="0" width="91" height="36"/>'+comp('SHORT_TEXT')+comp('RANGED_VALUE')+'<Complication type="EMPTY"/></ComplicationSlot>\n'
def clk(f,h,z):return f'<DigitalClock x="206" y="174" width="215" height="84"><Variant mode="AMBIENT" target="alpha" value="150"/><TimeText x="0" y="0" width="215" height="84" format="{f}" hourFormat="{h}" align="START"><Font family="SYNC_TO_DEVICE" size="{z}" weight="BOLD" color="#FFFFFFFF"/></TimeText></DigitalClock>'
clock=cond([('[IS_24_HOUR_MODE]',clk('hh:mm','24',72))],clk('h:mm','12',76))
active=weather+ring(76,72,106,WXC)+ring(32,178,106,STC)+img(65,188,40,'steps')+text(42,232,86,32,25,'%d',('[STEP_COUNT]',),'CENTER','NORMAL')
active+=ring(90,284,106,HRC)+img(123,296,40,'heart')+text(100,338,86,32,25,'%d',('[HEART_RATE]',),'CENTER','NORMAL')
active+=img(312,76,26,'ic_sunrise',False)+img(312,360,26,'ic_sunset',False)+rect(198,70,3,312)+rect(206,256,190,3)+img(131,49,18,'ic_watch')+text(150,40,72,36,28,'%d%%',('[BATTERY_PERCENT]',))
active+=cond([('[IS_24_HOUR_MODE]','<Group name="none" x="0" y="0" width="1" height="1"/>')],text(206,142,80,34,28,'%s',("[HOUR_0_23] &lt; 12 ? &quot;AM&quot; : &quot;PM&quot;",)))+text(206,312,100,34,26,'%s',('[DAY_OF_WEEK_S]',))+moon
active+='<ListConfiguration id="place">'+''.join(f'<ListOption id="{c[0]}">{place(*c)}</ListOption>' for c in CITIES)+'</ListConfiguration>\n'
sun="""<Group name="sundot" x="0" y="0" width="450" height="450" pivotX="0.5" pivotY="0.5"><Variant mode="AMBIENT" target="alpha" value="0"/><Transform target="angle" value="180+([HOUR_0_23]*60+[MINUTE])*0.25"/><PartDraw x="0" y="0" width="450" height="450"><Ellipse x="213" y="3" width="24" height="24"><Fill color="#FFF7F700"/></Ellipse></PartDraw></Group>\n"""
hide='<Variant mode="AMBIENT" target="alpha" value="110"/>'
xml=f'''<?xml version="1.0" encoding="utf-8"?>
<WatchFace width="450" height="450" clipShape="CIRCLE"><Metadata key="CLOCK_TYPE" value="DIGITAL"/><Metadata key="PREVIEW_TIME" value="10:10:00"/>
<UserConfigurations><ListConfiguration id="place" displayName="place" defaultValue="{os.environ.get('SOLARSYNC_CITY',DEFAULT)}">{''.join(f'<ListOption id="{c[0]}" displayName="city_{c[0]}"/>' for c in CITIES)}</ListConfiguration><ColorConfiguration id="theme" displayName="theme" defaultValue="{os.environ.get('SOLARSYNC_THEME','0')}"><ColorOption id="0" displayName="theme_pride" colors="#FFC766C1 #FF4D274B #FFDA0075 #FFC766C1 #FF0B4FD0"/><ColorOption id="1" displayName="theme_purple" colors="#FF8A14A8 #FF3A0A48 #FF8A14A8 #FF8A14A8 #FF8A14A8"/></ColorConfiguration></UserConfigurations>
<Scene backgroundColor="#FF000000"><Group name="active" x="0" y="0" width="450" height="450">{hide}{active}{sun}</Group>
{slot.replace('<DefaultProviderPolicy',hide+'<DefaultProviderPolicy',1)}{clock}</Scene></WatchFace>'''
for kv in filter(None,FAKE.split(';')):
    k,v=kv.split('=',1);assert k in xml,k;xml=xml.replace(k,v)
open(B+'/res/raw/watchface.xml','w').write(xml)
open(B+'/res/xml/watch_face_info.xml','w').write('<?xml version="1.0" encoding="utf-8"?><WatchFaceInfo><Preview value="@drawable/preview"/><Category value="CATEGORY_EMPTY"/><AvailableInRetail value="false"/><Editable value="true"/></WatchFaceInfo>')
open(B+'/res/values/strings.xml','w').write('''<resources><string name="app_name">SolarSync</string><string name="place">Location</string>'''+''.join('<string name="city_%d">%s, %s</string>'%(c[0],c[1].replace("'","\\'"),c[2]) for c in CITIES)+'''<string name="theme">Colors</string><string name="theme_pride">PinkPurpleBlue</string><string name="theme_purple">Purple</string><string name="phone_battery">Phone battery</string></resources>''')
p=Image.new('RGB',(450,450));d=ImageDraw.Draw(p);d.ellipse((10,10,440,440),outline=(77,39,75),width=11);d.arc((10,10,440,440),205,345,fill=(199,102,193),width=11)
for x,y,c in((76,72,(218,0,117)),(32,178,(199,102,193)),(90,284,(11,79,208))):d.ellipse((x,y,x+106,y+106),outline=c,width=8)
if os.path.exists(R+'/preview.png'):p=Image.open(R+'/preview.png').convert('RGBA').resize((450,450),Image.LANCZOS)
p.save(B+'/res/drawable-nodpi/preview.png')
open(B+'/AndroidManifest.xml','w').write('''<?xml version="1.0" encoding="utf-8"?><manifest xmlns:android="http://schemas.android.com/apk/res/android" package="'''+PKG+'''" android:versionCode="1" android:versionName="2.0.0"><uses-sdk android:minSdkVersion="34" android:targetSdkVersion="34"/><uses-feature android:name="android.hardware.type.watch"/><application android:label="@string/app_name" android:hasCode="false"><meta-data android:name="com.google.android.wearable.standalone" android:value="true"/><property android:name="com.google.wear.watchface.format.version" android:value="2"/></application></manifest>''')
def run(*a):subprocess.run(a,check=True)
import xml.dom.minidom as m;m.parse(B+'/res/raw/watchface.xml')
run(TOOLS+'/aapt2','compile','--dir',B+'/res','-o',B+'/res.zip')
run(TOOLS+'/aapt2','link','-I',JAR,'--manifest',B+'/AndroidManifest.xml','-o',B+'/u.apk',B+'/res.zip')
run(TOOLS+'/zipalign','-f','4',B+'/u.apk',B+'/a.apk')
if KEYSTORE:  # apksigner asks for the password itself; it is never stored or passed here
    run(TOOLS+'/apksigner','sign','--ks',KEYSTORE,'--ks-key-alias',os.environ.get('SOLARSYNC_KEY_ALIAS','solarsync'),'--out',R+'/solarsync.apk',B+'/a.apk')
else:
    ks=os.path.expanduser('~/.android/debug.keystore')
    if not os.path.exists(ks):
        os.makedirs(os.path.dirname(ks),exist_ok=True)
        run('keytool','-genkeypair','-keystore',ks,'-storepass','android','-keypass','android','-alias','androiddebugkey','-keyalg','RSA','-validity','10000','-dname','CN=Android Debug,O=Android,C=US')
    run(TOOLS+'/apksigner','sign','--ks',ks,'--ks-pass','pass:android','--out',R+'/solarsync.apk',B+'/a.apk')
run(TOOLS+'/apksigner','verify',R+'/solarsync.apk');print('built',R+'/solarsync.apk',PKG)
