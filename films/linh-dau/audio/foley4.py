"""foley4.py: the synthesised effects of episode 4 (chalk, portal, gavel, wallet, wiping …), written for the first version of that film. foley.py takes from here what it does not have itself."""
import numpy as np, soundfile as sf
from pathlib import Path
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from inst import SR, T, lp, hp, bp, mf, rng, ks, cel, brass, timp, wood, clap as hclap, crash
nz = lambda d: rng.standard_normal(int(round(d*SR))); norm = lambda x: x/(np.abs(x).max()+1e-9); xp = lambda d, tau: np.exp(-T(d)/tau); hann = lambda d: np.sin(np.pi*T(d)/d)
def pad2(*xs): n = max(len(x) for x in xs); return sum(np.pad(x, (0, n-len(x))) for x in xs)
def dl(x, d): return np.pad(x, (int(d*SR), 0))
def swp(f0, f1, d, c=1.): t = T(d); return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**((t/d)**c))/SR)
def nswp(f0, f1, d, q=.4):   # noise through a moving band
    x, y = nz(d), None; y = np.zeros_like(x); n = len(x)
    for i in range(0, n, 480): f = f0*(f1/f0)**(i/n); s = bp(x[max(0, i-2400):i+480], max(30, f*(1-q)), min(f*(1+q), 20000)); y[i:i+480] = s[-len(y[i:i+480]):]
    return y
def fd(x, a=.004, r=.02): x = x.copy(); A, R = min(len(x), int(a*SR)+1), min(len(x), int(r*SR)+1); x[:A] *= np.linspace(0, 1, A); x[-R:] *= np.linspace(1, 0, R); return x
thump = lambda f=70, tau=.09, d=.35: np.sin(2*np.pi*np.cumsum(f*(1+1.4*np.exp(-T(d)/.018)))/SR)*xp(d, tau)
woodhit = lambda f=240, d=.25: norm(sum(np.sin(2*np.pi*f*k*T(d))*xp(d, tau)*a for k, tau, a in ((1, .05, 1), (2.7, .025, .6), (5.1, .012, .4)))+bp(nz(d), 800, 5000)*xp(d, .006))
def slurp(d): t = T(d); am = uniform_filter1d(maximum_filter1d((rng.random(len(t)) > .9990).astype(float), int(.014*SR)), int(.01*SR)); return fd(norm(bp(nz(d), 800, 3300)*(.2+am*2.2)*(.7+.3*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/d)**.5), .02, .05)
def slurp_end(d): t = T(d); g = (np.sin(2*np.pi*(17+9*t/d)*t) > .1).astype(float); g = uniform_filter1d(g, int(.006*SR)); return fd(norm(bp(nz(d), 350, 2600)*g*(1+.6*np.sin(2*np.pi*90*t))), .02, .06)
def chalk(d):   # strokes of chalk on slate
    out = np.zeros(int(d*SR)); t = 0
    while t < d-.05: L = .05+rng.random()*.09; s = hp(bp(nz(L), 1600, 7500), 1200)*hann(L)**.5; s[:int(.004*SR)] += 1.5*hp(nz(.004), 1500)[:int(.004*SR)]; i = int(t*SR); out[i:i+len(s)] += s[:len(out)-i]*(.6+.4*rng.random()); t += L+.02+rng.random()*.05
    return norm(out)
def chalk_spiral(d): t = T(d); f = 900+1500*(t/d); return fd(norm(bp(nz(d), 1500, 8000)*(.6+.4*np.sin(2*np.pi*(6+9*t/d)*t))+.35*np.sin(2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*7*t)))/SR)*(t/d)), .03, .05)
def portal_open(): d = 1.7; t = T(d); return norm(np.sin(2*np.pi*np.cumsum(38+70*np.exp(-t/.12))/SR)*xp(d, .5)+.7*nswp(6000, 260, d)*xp(d, .5)+.3*sum(np.sin(2*np.pi*np.cumsum(mf(m)*(1+.15*t/d+.01*np.sin(2*np.pi*6*t)))/SR) for m in (57, 64, 69))*hann(d)/3+.25*hp(nz(d), 6000)*(rng.random(len(t)) > .998)*4)
def windy(d, lo=250, hi=1100): t = T(d); return fd(norm(sum(bp(nz(d), lo*k, hi*k)*(.5+.5*np.sin(2*np.pi*(.5+.23*k)*t+k*2)) for k in (1, 1.6, 2.3))), .25, .35)
def paper(): d = .3; t = T(d); return norm(hp(nz(d), 2200)*(uniform_filter1d((rng.random(len(t)) > .985).astype(float), 160)*14+.12)*hann(d))
def gavel(): return norm(pad2(woodhit(310), thump(95, .08)*.9, dl(woodhit(290)*.35, .085)))
def stamp(ok): b = pad2(thump(60, .14)*1.1, woodhit(170)*.6, bp(nz(.12), 400, 3000)*xp(.12, .02)*.7); return norm(pad2(b, dl(pad2(cel(.4, 76), dl(cel(.6, 83), .08))*.55, .06)) if ok else pad2(b, dl(pad2(brass(.18, [50, 53], 1, 1600), dl(brass(.42, [45, 48], 1, 1300), .2))*.6, .08)))
def ding(m=88, tau=.6): t = T(1.4); f = float(mf(m)); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/.12)+.2*np.sin(2*np.pi*5.4*f*t)*np.exp(-t/.05))*np.exp(-t/tau)
def moth(d): t = T(d); return fd(norm(bp(nz(d), 200, 1400)*np.maximum(0, np.sin(2*np.pi*22*t))**2*(.6+.4*np.sin(2*np.pi*1.3*t))), .1, .25)
def sneeze(): return norm(pad2(nswp(900, 4500, .16)*np.linspace(.2, 1, int(.16*SR)), dl(nswp(5000, 500, .7, .6)*xp(.7, .2)*1.6, .14), dl(thump(80, .16), .14)))
def fly(d=.45): return norm(nswp(300, 2400, d)*hann(d)**1.5+.25*swp(300, 900, d)*hann(d))
def fly2(d): t = T(d); return fd(norm(nswp(400, 3500, d)*hann(d)+.5*np.sin(2*np.pi*np.cumsum(500+900*(t/d)+60*np.sin(2*np.pi*11*t))/SR)*(1-t/d)), .02, .1)
def fire(d): t = T(d); return fd(norm(lp(nz(d), 500)*.7+hp(nz(d), 1500)*uniform_filter1d((rng.random(len(t)) > .9994).astype(float), 60)*30), .05, .1)
def scrub(d): t = T(d); return fd(norm(bp(nz(d), 1800, 6000)*np.maximum(0, np.sin(2*np.pi*5.4*t))**.7), .02, .05)
def wipeb(d): t = T(d); return fd(norm(bp(nz(d), 350, 2600)*np.abs(np.sin(2*np.pi*1.45*t))**.8), .05, .1)
def thunder(): d = 3.; t = T(d); return norm(hp(nz(d), 900)*np.exp(-t/.05)*1.4+lp(np.cumsum(nz(d))-0, 200)*0+lp(nz(d), 170)*3*(np.exp(-t/.7))*(1+.5*np.sin(2*np.pi*2.3*t+1)*np.sin(2*np.pi*.9*t)))
def swirl(d): t = T(d); return fd(norm(nswp(300, 5000, d)*hann(d)**1.4+.35*swp(180, 1100, d)*hann(d)), .02, .05)
def squeak(): d = .11; t = T(d); return norm(np.sin(2*np.pi*(1700*t+30*np.sin(2*np.pi*22*t)/22))*hann(d)+.3*bp(nz(d), 2000, 6000)*hann(d))
def zipp(): d = .32; t = T(d); return norm(bp(nz(d), 2500, 9000)*(np.sin(2*np.pi*(70+140*t/d)*t) > 0)*hann(d))
def creak(): d = .55; t = T(d); return norm(bp(np.sign(np.sin(2*np.pi*np.cumsum(62+38*np.sin(2*np.pi*2.1*t))/SR)), 500, 2600)*hann(d))
def trumpet(): return norm(np.concatenate([brass(.13, [64, 69], 1, 5200), brass(.13, [64, 69], 1, 5200), brass(.5, [69, 73, 76], 1, 5200)]))
def fall(d): return norm(swp(1500, 220, d)*np.linspace(.4, 1, int(d*SR)))
def buzz(): d = .5; t = T(d); return norm(lp(np.sign(np.sin(2*np.pi*165*t)), 900)*(np.sin(2*np.pi*2*t) > -2)*fd(np.ones(len(t)), .02, .05))
def gulp(): return norm(swp(420, 110, .22, .6)*xp(.22, .07)+lp(nz(.22), 1200)*xp(.22, .02)*.5)
def popp(f=1.): return norm(swp(260*f, 900*f, .07, .7)*hann(.07)+0)
def rain(d): return fd(norm(bp(nz(d), 700, 9000)*.6+lp(nz(d), 500)*.5+hp(nz(d), 4000)*uniform_filter1d((rng.random(int(round(d*SR))) > .9985).astype(float), 40)*10), .8, .3)
FX = {"slam": (lambda: pad2(gavel()*.6, thump(62, .16), bp(nz(.3), 300, 2500)*xp(.3, .03), dl(paper()*.25, .05)), .95), "whoosh": (lambda: nswp(500, 3200, .28)*hann(.28), .32), "chalkTap": (lambda: norm(woodhit(900, .1)+hp(nz(.1), 2500)*xp(.1, .006)), .35), "pullback": (lambda: nswp(1800, 300, .7)*hann(.7), .22), "ding": (lambda: ding(88), .3),
  "titleHit": (lambda: pad2(thump(48, .3, .9), crash(.5), woodhit(150)*.5), .75), "titleHit2": (lambda: pad2(thump(70, .12), ding(84, .4)*.4, popp()*.5), .5), "portalOpen": (portal_open, .8), "paper": (paper, .3), "fly": (fly, .38), "gulpPortal": (lambda: pad2(nswp(3000, 200, .5)*np.linspace(.2, 1, int(.5*SR)), dl(gulp(), .42), dl(popp(.6), .56)), .7), "trumpet": (trumpet, .34), "cloth": (lambda: lp(nz(.3), 1500)*hann(.3)**2, .22), "sparkle": (lambda: pad2(*[dl(cel(.4, m), i*.06) for i, m in enumerate((88, 91, 95, 100))]), .28),
  "snapz": (lambda: pad2(nswp(600, 5000, .16)*hann(.16), dl(thump(90, .05), .12)), .42), "sneakstep": (lambda: pad2(*[dl(wood(m), i*.13)*.8 for i, m in enumerate((72, 74, 76, 77))]), .3), "gavel": (gavel, .95), "stampBad": (lambda: stamp(False), .75), "stampGood": (lambda: stamp(True), .75), "freeze": (lambda: pad2(swp(900, 60, .5, .5)*xp(.5, .2), nswp(5000, 300, .5)*xp(.5, .15)), .5), "slipper": (lambda: norm(lp(nz(.09), 1800)*xp(.09, .015)+.6*thump(150, .02, .09)), .4), "pop": (popp, .42),
  "timeup": (lambda: pad2(ding(81), dl(ding(81), .16), dl(ding(81), .32)), .34), "emptyWhoosh": (lambda: nswp(1400, 250, .8)*hann(.8), .35), "tiltUp": (lambda: swp(300, 1300, .8, .8)*hann(.8), .16), "dingSmall": (lambda: ding(96, .35), .28), "key": (lambda: pad2(*[dl(ding(m, .12), i*.045) for i, m in enumerate((99, 103, 97, 101))]), .26), "strike": (lambda: nswp(1200, 5200, .22)*hann(.22), .34), "creak": (creak, .28), "sneeze": (sneeze, .95), "good": (lambda: pad2(cel(.3, 81), dl(cel(.5, 88), .07)), .36),
  "beep": (lambda: pad2(swp(1200, 1200, .08), dl(swp(1600, 1600, .08), .11)), .14), "pinky": (lambda: pad2(popp(1.6), dl(ding(93, .3)*.5, .04)), .32), "thud": (lambda: pad2(thump(68, .1), lp(nz(.2), 900)*xp(.2, .03)), .7), "click": (lambda: norm(hp(nz(.03), 1500)*xp(.03, .004)), .3), "deskSoft": (lambda: pad2(thump(120, .05), lp(nz(.2), 1200)*xp(.2, .02)), .45), "ideaTing": (lambda: ding(93, .8), .4), "glint": (lambda: pad2(ding(100, .5), dl(ding(104, .5)*.6, .05)), .22), "squeak": (squeak, .14), "gulp": (gulp, .75), "zip": (zipp, .3),
  "clap": (lambda: pad2(lp(hclap(), 2500), thump(110, .03, .2)), .4), "flick": (lambda: pad2(*[dl(norm(hp(nz(.03), 2500)*xp(.03, .005)), x) for x in (0, .09, .15, .31)]), .28), "thunder": (thunder, .95), "buzz": (buzz, .3), "blip": (lambda: swp(700, 1100, .09)*hann(.09), .3)}
LONG = {"slurp": (slurp, .34), "slurpEnd": (slurp_end, .5), "chalk": (chalk, .3), "chalkSpiral": (chalk_spiral, .3), "wind": (lambda d: windy(d, 300, 1500), .5), "moth": (moth, .32), "fly2": (fly2, .4), "fire": (fire, .22), "scrub": (scrub, .24), "fall": (fall, .3), "wipeBoard": (wipeb, .4), "swirl": (swirl, .55), "rain": (rain, .1), "gust": (lambda d: windy(d, 200, 900), .26)}
ROOM = {"gavel", "stampBad", "stampGood", "trumpet", "slam", "thud", "cough"}
def cough(): x, _ = sf.read(Path(__file__).resolve().parents[1]/"crowd/cough-1.flac"); r = np.flatnonzero(np.abs(x) > .03*np.abs(x).max()); return norm(x[r[0]:r[-1]][:int(.8*SR)])
FX["cough"] = (cough, .22); FX["blip"] = (lambda: norm(swp(700, 1100, .1)*hann(.1)), .28); FX["thud2"] = FX["thud"]
