import re,sys,os,shutil,glob
src,dst,variant=sys.argv[1],sys.argv[2],sys.argv[3]   # variant: A (all brand) | B (Claude windows keep coral)
if os.path.exists(dst): shutil.rmtree(dst)
os.makedirs(dst)
for name in os.listdir(src):
    if name in ('.hyperframes','work','node_modules','renders'): continue
    s=os.path.join(src,name); d=os.path.join(dst,name)
    if name=='assets':
        os.makedirs(d)
        for a in os.listdir(s):
            if a=='talk.mp4': os.symlink(os.path.join(s,a),os.path.join(d,a))
            elif os.path.isdir(os.path.join(s,a)): shutil.copytree(os.path.join(s,a),os.path.join(d,a))
            else: shutil.copy(os.path.join(s,a),os.path.join(d,a))
    elif os.path.isdir(s): shutil.copytree(s,d)
    else: shutil.copy(s,d)
GREY={'0d0d0d':'060a18','0f0f0f':'070c1c','141414':'0a1124','151515':'101c40','161616':'0a1126','1a1a1a':'0d1530','1c1c1c':'0f1834','1f1f1f':'111b3a','242424':'14203f','262626':'152243','2a2a2a':'1d2c56','2c2c2c':'1f2f5a','2e2e2e':'21325e','303030':'243665','3a3a3a':'2c4076','4a4a4a':'3d528a','5a5a5a':'50659c','6a6a6a':'6b7ba0','8a8a8a':'8698bd','9a9a9a':'a8bbdd','fafafa':'f2f7ff','2a201c':'0c2444','2c1a1b':'2a1632','16241c':'0b2a2c','2fa36b':'14c476','f04f55':'ff5c7a'}
CLAUDE_FILES={'s01-refuse.html','s17-read.html','s20-ceo.html','a02-answer.html','a05-sentence.html','b04-refusal.html','b13-signoff.html'}
def coral(t):
    t=re.sub(r'(background:\s*)#de7356',r'\1linear-gradient(135deg,#39a0ff 0%,#2e6cff 100%)',t,flags=re.I)
    t=re.sub(r'(background-color:\s*|backgroundColor:\s*["\']|fill=["\']|fill:\s*["\']?|background:\s*["\'])#de7356',r'\g<1>#2e7bff',t,flags=re.I)
    t=re.sub(r'#de7356','#34d6f7',t,flags=re.I)
    t=re.sub(r'rgba\(\s*222\s*,\s*115\s*,\s*86',r'rgba(52,214,247',t)
    return t
def fonts(t):
    t=re.sub(r'(["\'])Archivo Black\1\s*,\s*sans-serif',r'\1Montserrat\1,sans-serif;font-weight:900 !important',t)
    t=re.sub(r'(["\'])Inter\1',r'\1Montserrat\1',t)
    return t
def greys(t):
    return re.sub(r'#([0-9a-fA-F]{6})\b',lambda m:'#'+GREY.get(m.group(1).lower(),m.group(1)),t)
files=glob.glob(dst+'/compositions/*.html')+glob.glob(dst+'/assets/*.css')+glob.glob(dst+'/assets/*.js')+[dst+'/index.html']
for f in files:
    t=open(f).read(); base=os.path.basename(f)
    keep = variant=='B' and base in CLAUDE_FILES
    if base=='kit.css' and variant=='B':
        parts=re.split(r'(/\* -{5,} [^*]* -{5,} \*/)',t); out=[]; cw=False
        for p in parts:
            if p.startswith('/* -----'): cw='Claude window' in p; out.append(p)
            else: out.append(p if cw else coral(p))
        t=''.join(out)
    elif not keep: t=coral(t)
    t=greys(fonts(t))
    open(f,'w').write(t)
open(dst+'/assets/kit.css','a').write('''
/* ---------- Navy theme ---------- */
.k-canvas{background:
  radial-gradient(ellipse 70% 55% at 50% -8%, rgba(46,123,255,.26), rgba(46,123,255,0) 70%),
  radial-gradient(ellipse 50% 40% at 100% 100%, rgba(52,214,247,.10), rgba(52,214,247,0) 70%),
  linear-gradient(rgba(120,160,230,.055) 1px, transparent 1px) 0 0/96px 96px,
  linear-gradient(90deg, rgba(120,160,230,.055) 1px, transparent 1px) 0 0/96px 96px,
  #060a18 !important;}
.k-card,.cw{border-color:rgba(140,170,230,.20) !important;box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 30px 80px rgba(0,0,0,.55) !important;}
.chip{background:rgba(10,17,38,.86) !important;border:1px solid rgba(52,214,247,.38) !important;box-shadow:0 0 0 1px rgba(52,214,247,.10),0 18px 44px rgba(0,0,0,.5) !important;}
#brand-bug{position:absolute;left:64px;top:52px;display:flex;align-items:flex-end;gap:14px;z-index:60;font-family:"Montserrat",sans-serif;font-weight:900;font-size:30px;letter-spacing:.02em;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.55);}
#brand-bug .bars{display:flex;align-items:flex-end;gap:5px;height:40px;}
#brand-bug .bars i{width:9px;border-radius:3px;display:block;}
#brand-bug .bars i:nth-child(1){height:17px;background:#2e7bff}#brand-bug .bars i:nth-child(2){height:27px;background:#34d6f7}#brand-bug .bars i:nth-child(3){height:40px;background:linear-gradient(135deg,#8bd1fa,#34d6f7 50%,#2e7bff)}
#brand-bug span{line-height:1;padding-bottom:4px}
''')
t=open(dst+'/index.html').read()
bug='<div id="brand-bug" class="clip" data-start="0" data-duration="384.5" data-track-index="9" data-track-kind="graphics"><div class="bars"><i></i><i></i><i></i></div><span>YOUR BRAND</span></div>\n      <!-- PART A START -->'
assert '<!-- PART A START -->' in t
open(dst+'/index.html','w').write(t.replace('<!-- PART A START -->',bug,1))
print('themed',variant,len(files),'files')
