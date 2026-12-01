from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import cairosvg, shutil, json, math, csv, zipfile
import numpy as np
root=Path('/mnt/data/bancakan_living_circuits_kit'); src=Path('/mnt/data')
for d in ['01_references/original','01_references/crops','02_assets/signature_glyphs','02_assets/hero_ribbons','02_assets/connectors','02_assets/decorative','02_assets/functional_icons','02_assets/textures','02_assets/optical_glyph_previews','03_composition_kits','04_contact_sheets','05_guides','06_vector_sources']:(root/d).mkdir(parents=True,exist_ok=True)
refs={'image.png':'previous_bancakan_feed.png','image(1).png':'jogjadevs_feed.png','image(2).png':'selected_living_circuits_moodboard.png','image(3).png':'announcement_rev00_rev01.png','a_detailed_description_of_a_single_composite_image.png':'silicon_playground_moodboard.png','a_large_highly_detailed_colorful_graphic_design.png':'four_concepts_board_variant_2.png','a_large_highly_detailed_graphic_design_moodboard.png':'four_concepts_board_variant_1.png','a_single_composite_image_a_2_2_grid_of_four_detai.png':'four_concepts_board_overview.png'}
for a,b in refs.items():shutil.copy2(src/a,root/'01_references/original'/b)
im=Image.open(src/'image(2).png')
# Exact crop coordinates from selected 718 x 490 board; retain native resolution.
for name,b in {'hero_ribbons_and_people':(164,3,712,211),'wordmark_studies':(13,156,169,258),'glyph_library':(188,221,348,308),'palette':(10,326,211,360),'material_photo_treatment':(218,326,363,390),'social_templates':(360,199,711,365),'stage':(12,400,355,483),'wayfinding':(370,376,483,481),'merchandise':(484,375,713,483),'theme':(10,260,204,321)}.items(): im.crop(b).save(root/'01_references/crops'/f'{name}.png')
# Larger source quadrant is useful in addition to small selected board.
for f in ['a_single_composite_image_a_2_2_grid_of_four_detai.png','a_large_highly_detailed_colorful_graphic_design.png','a_large_highly_detailed_graphic_design_moodboard.png']:
 a=Image.open(src/f); a.crop((768,0,1536,512)).save(root/'01_references/crops'/f'{refs[f][:-4]}_living_circuits.png')
cream='#FCF4E9'; forest='#064C39'; green='#009D67'; purple='#7443FA'; coral='#FF785F'; lime='#CBF94E'; pink='#E995CD'; blue='#307CF4'
colors=[green,lime,coral,pink,purple,blue]; manifest=[]
# Paths on 100x100 canonical artboard. Output is schematic (not physically rendered).
G=[('infinity','M50 50 C23 8 8 22 12 52 C16 81 38 73 50 50 C77 8 92 22 88 52 C84 81 62 73 50 50Z','continuous optical pathway','endless possibilities'),('resonator','M50 16 A34 34 0 1 1 49.99 16Z','microring resonator','continuity'),('clover',' '.join([f'M50 50 C{a} {b} {c} {d} {e} {f} C{g} {h} {j} {k} 50 50' for a,b,c,d,e,f,g,h,j,k in [(25,36,32,15,50,15,68,15,75,36),(64,25,85,32,85,50,85,68,64,75),(75,64,68,85,50,85,32,85,25,64),(36,75,15,68,15,50,15,32,36,25)]]),'interconnected loops','gathering'),('splitter','M14 78 Q50 78 50 50 Q50 20 84 18 M50 50 Q50 80 84 82','Y-branch waveguide','sharing knowledge'),('bloom','', 'radial optical geometry','growth and creativity'),('coupler','M37 17 A22 31 0 1 1 36.99 17Z M63 21 A22 31 0 1 1 62.99 21Z','coupled optical rings','collaboration'),('soft_cross','M39 14 Q50 5 61 14 V39 H86 Q95 50 86 61 H61 V86 Q50 95 39 86 V61 H14 Q5 50 14 39 H39Z','intersecting waveguides','disciplines meeting'),('spiral','M16 66 A36 36 0 1 1 84 35 A26 26 0 1 1 36 67 A16 16 0 1 1 63 47','coiled waveguide','exploration')]
# helper SVG markup
ramp=[green,lime,'#FF926D','#F49ACB',purple,blue]
def defs():
 return '<defs><linearGradient id="g" x1="0%" y1="100%" x2="100%" y2="0%">'+''.join(f'<stop offset="{i/(len(ramp)-1):.3f}" stop-color="{c}"/>' for i,c in enumerate(ramp))+'</linearGradient><linearGradient id="shine" x1="0" y1="0" x2="0.2" y2="1"><stop stop-color="white" stop-opacity=".65"/><stop offset=".45" stop-color="white" stop-opacity=".05"/><stop offset=".72" stop-color="#32254D" stop-opacity=".04"/><stop offset="1" stop-color="#32254D" stop-opacity=".30"/></linearGradient></defs>'
def path(d,stroke=forest,w=7,fill='none',extra=''):return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def circle(x,y,r,fill=green,stroke='none',w=1):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def wrap(body,w=100,h=100):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{defs()}{body}</svg>'
def emit(id,name,cat,body,desc,role,w=100,h=100,size=768,variant='primary',source=True):
 folder=root/'02_assets'/cat if cat!='composition_kits' else root/'03_composition_kits'; folder.mkdir(exist_ok=True)
 stem=f'{id}_{name}'; png=folder/(stem+'.png'); svg=wrap(body,w,h)
 cairosvg.svg2png(bytestring=svg.encode(),write_to=str(png),output_width=size,output_height=round(size*h/w))
 if source:(root/'06_vector_sources'/(stem+'.svg')).write_text(svg)
 manifest.append(dict(id=id,name=name,category=cat,variant=variant,inspiration=desc,composition_role=role,preview=str(png.relative_to(root)),source_svg=f'06_vector_sources/{stem}.svg' if source else '',status='schematic_unapproved',production_note='2D visual study; not verified in Penpot or Blender'))
 return png

def gb(i,d,stroke,w):
 if i==4:return ''.join(path('M50 44 Q30 24 50 12 Q70 24 50 44',stroke,w,extra=f'transform="rotate({a} 50 50)"') for a in range(0,360,60))
 return path(d,stroke,w)
for i,(name,d,desc,meaning) in enumerate(G):
 id=f'G{i+1:02}'
 emit(id,name,'signature_glyphs',gb(i,d,'url(#g)',10),desc,meaning)
 emit(id+'-L1',name,'signature_glyphs',gb(i,d,forest,7.5),desc,'monochrome small-scale '+meaning,variant='solid')
 emit(id+'-L3',name,'optical_glyph_previews',gb(i,d,'#5C3F85',13)+gb(i,d,'url(#g)',12)+gb(i,d,'url(#shine)',12),desc,'optical treatment mockup; replace with Blender render',variant='2.5D_mockup')
R=[('s_wave','M-8 65 C25 -6 60 1 80 38 S140 93 208 15','edge-to-edge / landscape'),('open_loop','M-8 71 C55 96 127 3 77 17 C31 26 53 101 115 70 S170 33 208 52','portrait wrap'),('vertical_flow','M56 -8 C137 9 10 33 56 68 S105 93 48 138','portrait/story'),('corner_sweep','M-8 75 Q5 6 91 13 Q170 15 208 82','corner framing'),('double_loop','M-8 66 C45 -12 82 10 57 47 S47 99 90 54 S156 4 208 70','immersive hero'),('diagonal_twist','M-8 89 Q35 10 66 53 T127 41 T208 6','countdown/dynamic'),('orbit','M100 16 A88 29 0 1 1 99.99 16Z','surround text or portrait'),('parallel_ribbons','M-8 32 Q45 -12 100 33 T208 32 M-8 69 Q45 25 100 70 T208 69','wide stage')]
for i,(name,d,role) in enumerate(R):
 w,h=(110,130) if i==2 else (200,100)
 # a flat layered preview, not 3D. Edge crops intentionally allowed.
 body=path(d,'#523B84',17)+path(d,'url(#g)',16)+path(d,'url(#shine)',16)
 emit(f'R{i+1:02}',name,'hero_ribbons',body,'photonic waveguide / optical flow',role,w,h,1200)
C=[('branch','M12 84 Q50 84 50 50 Q50 16 88 16 M50 50 Q50 84 88 84','connect communities'),('junction','M12 16 Q50 16 50 50 T88 84 M88 16 Q50 16 50 50 T12 84','connect tracks'),('optical_route','M10 22 H35 Q45 22 45 34 V62 Q45 74 58 74 H90','guide the eye'),('coupling','M10 25 Q50 25 50 50 T90 75 M10 75 Q50 75 50 50 T90 25','partner collaboration'),('bridge','M12 82 V55 A38 38 0 0 1 88 55 V82','frame content'),('terminal','M14 82 H37 Q50 82 50 67 V20','anchor ribbon')]
for i,(n,d,role) in enumerate(C):emit(f'C{i+1:02}',n,'connectors',path(d,[green,purple,coral][i%3],8)+(circle(50,18,8,'none',green,5) if i==5 else ''),'optical interconnect',role)
D=[('spark',path('M50 13 Q56 44 87 50 Q56 56 50 87 Q44 56 13 50 Q44 44 50 13Z','none',0,lime),'emphasis'),('petals',''.join(f'<ellipse cx="50" cy="31" rx="12" ry="20" fill="{green}" transform="rotate({a} 50 50)"/>' for a in range(0,360,90)),'festive decoration'),('photon',circle(25,70,7,purple)+circle(50,50,11,purple)+circle(76,28,15,purple),'direction and movement'),('ripple',''.join(circle(50,50,r,'none',coral,3.5) for r in [10,22,35]),'expansion'),('wave',path('M12 57 Q26 16 39 49 T64 49 T88 39',green,9),'small gap filler'),('segments',''.join(f'<rect x="45" y="13" width="10" height="19" rx="5" fill="{purple}" transform="rotate({a} 50 50)"/>' for a in range(0,360,60)),'technical accent'),('orbit_dots','<ellipse cx="50" cy="50" rx="35" ry="18" transform="rotate(-35 50 50)" fill="none" stroke="#7443FA" stroke-width="2"/>'+circle(23,69,7,coral)+circle(74,31,9,purple)+circle(50,50,8,green),'dynamic framing'),('burst',''.join(f'<rect x="45" y="12" width="10" height="76" rx="5" fill="{coral}" transform="rotate({a} 50 50)"/>' for a in range(0,180,45)),'celebration')]
for i,(n,b,role) in enumerate(D):emit(f'D{i+1:02}',n,'decorative',b,'optical emission / signal / dispersion',role)
# Original simplified functional pictograms: 24 grid; no third-party icon file copied.
F=[('talks','M9 4 Q12 1 15 4 V11 A3 3 0 0 1 9 11Z M6 10 V11 A6 6 0 0 0 18 11 V10 M12 17 V21 M9 21 H15'),('workshop','M8 6 L2 12 L8 18 M16 6 L22 12 L16 18 M14 4 L10 20'),('community','M8 12 A3 3 0 1 0 7.99 12 M17 12 A3 3 0 1 0 16.99 12 M2 21 V19 Q2 14 8 14 Q14 14 14 19 V21 M15 14 Q22 14 22 20'),('discussion','M3 4 H18 V15 H10 L5 19 V15 H3Z M19 8 H22 V20 H18 L15 22 V19'),('technology','M6 6 H18 V18 H6Z M9 9 H15 V15 H9Z M9 2 V6 M15 2 V6 M9 18 V22 M15 18 V22 M2 9 H6 M2 15 H6 M18 9 H22 M18 15 H22'),('ai_robotics','M5 8 Q5 6 7 6 H17 Q19 6 19 8 V18 H5Z M12 6 V2 M2 10 V15 M22 10 V15 M9 11 V12 M15 11 V12 M9 15 H15'),('innovation','M9 18 Q9 15 6 12 A7 7 0 1 1 18 12 Q15 15 15 18Z M9 21 H15 M12 1 V2'),('food_chill','M4 5 H17 V14 Q17 19 10 19 Q4 19 4 14Z M17 7 H20 Q24 10 20 13 H17 M2 22 H20'),('venue','M12 22 Q2 11 5 6 A8 8 0 0 1 19 6 Q22 11 12 22Z M12 7 A3 3 0 1 0 12.01 7'),('schedule','M3 5 H21 V21 H3Z M3 10 H21 M8 2 V7 M16 2 V7 M8 14 H10 M14 14 H16 M8 17 H10'),('registration','M3 6 H21 V10 Q16 12 21 14 V18 H3 V14 Q8 12 3 10Z M13 6 V8 M13 11 V13 M13 16 V18'),('wayfinding','M3 12 H20 M14 6 L20 12 L14 18')]
for i,(n,d) in enumerate(F):emit(f'F{i+1:02}',n,'functional_icons',path(d,forest,1.7),'rounded functional pictogram',n.replace('_',' '),24,24,512)
# Textures: original procedural studies, not actual material photography.
for i,n in enumerate(['optical_film','light_caustics','paper_grain','waveguide','resonator_array','photon_matrix']):
 id=f'T{i+1:02}'; file=root/'02_assets/textures'/f'{id}_{n}.png'
 if i<3:
  rng=np.random.default_rng(42+i); yy,xx=np.mgrid[0:768,0:768]; x=xx/768;y=yy/768
  if i==2:
   a=np.zeros((768,768,3))+np.array([252,244,233]); a+=rng.normal(0,2.6,(768,768,1)); a+=2*np.sin(x*80+y*50)[...,None]
  else:
   c=np.array([[0,157,103],[203,249,78],[255,146,109],[244,154,203],[116,67,250],[48,124,244]],float)
   u=(x*.65+y*.35+.13*np.sin(8*x-4*y)+.06*np.cos(14*y+7*x))%1; v=u*5; j=np.minimum(v.astype(int),4); a=c[j]*(1-(v-j)[...,None])+c[j+1]*(v-j)[...,None]; glow=(.14+.22*(.5+.5*np.sin(15*x+10*y+2*np.sin(y*8)))**5)[...,None]; a=a*(1-glow)+255*glow
   if i==1:
    z=(.5+.5*np.sin(23*x+8*np.sin(5*y)+6*np.cos(6*x-9*y)))**10; a=a*(.2+.25*z[...,None])+np.array([252,244,233])*(.8-.25*z[...,None])
  Image.fromarray(np.clip(a,0,255).astype('uint8')).save(file);manifest.append(dict(id=id,name=n,category='textures',variant='primary',inspiration='procedural optical surface' if i<2 else 'paper texture',composition_role='background study',preview=str(file.relative_to(root)),source_svg='',status='schematic_unapproved',production_note='synthetic 2D texture, not physical render'))
 else:
  if i==3:b=''.join(path(f'M-10 {j*14} Q25 {j*14-25} 55 {j*14} T110 {j*14}',colors[j%6],1.8) for j in range(9))
  elif i==4:b=''.join(circle(10+x*20,10+y*20,6,'none',colors[(x+y)%6],1.8)+path(f'M{x*20+1} {y*20+18} H{x*20+19}',colors[(x+y)%6],1.1) for y in range(5) for x in range(5))
  else:b=''.join(circle(5+x*10,5+y*10,1+2*abs(math.sin((y*10+x)*.8)),colors[(x//3+y//3)%6]) for y in range(10) for x in range(10))
  emit(id,n,'textures',f'<rect width="100" height="100" fill="{cream}"/>'+b,'photonic array','repeating background pattern')
# six layout kits, clearly wireframe rather than approved posters
for i,(n,role) in enumerate([('edge_to_edge_flow','main announcement'),('portrait_surround','speaker'),('optical_frame','information-heavy'),('glyph_cluster','community'),('photonic_landscape','stage/wide'),('corner_framing','schedule/sponsor')]):
 w,h=170,200; b=f'<rect width="{w}" height="{h}" fill="{cream}"/>'
 rpaths=['M-15 80 Q20 6 65 95 T185 80 M-20 170 Q20 100 70 160 T185 145','M-10 143 Q-15 40 93 52 T185 147','M-20 25 Q80 -20 150 25 Q190 70 143 112 T165 210 M-20 105 Q40 96 22 152 T40 210','', 'M-20 75 Q50 -15 94 75 T190 85 M-20 112 Q50 22 94 112 T190 122 M-20 149 Q50 59 94 149 T190 159','M-20 60 Q24 -5 55 0 M185 130 Q100 120 122 183 Q134 205 185 205 M-15 185 Q25 129 55 184']
 b+=path(rpaths[i],'url(#g)',20) if rpaths[i] else ''.join(circle(42+j*43,100+math.sin(j*2)*25,22,'none',colors[j],11) for j in range(3))
 if i==1:b+=circle(92,85,24,'#D5B8A0')+path('M45 178 Q42 108 92 108 Q142 108 145 178','none',0,forest)+path('M-10 158 Q60 98 100 150 T185 130','url(#g)',21)
 elif i!=3:b+=f'<rect x="30" y="65" width="105" height="55" rx="5" fill="{cream}" opacity=".95"/>'+''.join(f'<rect x="40" y="{76+j*12}" width="{80-j*10}" height="5" rx="2" fill="{forest}" opacity=".6"/>' for j in range(3))
 b+=f'<rect x="8" y="7" width="154" height="20" rx="3" fill="{cream}"/><text x="12" y="20" font-family="sans-serif" font-size="11" font-weight="bold" fill="{forest}">BANCAKAN 2026</text><rect x="8" y="184" width="154" height="10" rx="3" fill="{forest}"/>'
 emit(f'K{i+1:02}',n,'composition_kits',b,'layout composition schematic',role,w,h,850)
# contact sheets, using the actual PNGs rather than placeholders.
fontpath='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def sheet(name,items,title,cols=4,tilew=320,tileh=240):
 rows=math.ceil(len(items)/cols); W=cols*tilew+48;H=rows*tileh+116
 canvas=Image.new('RGB',(W,H),cream); dr=ImageDraw.Draw(canvas); ft=ImageFont.truetype(bold,30); f=ImageFont.truetype(fontpath,14); fs=ImageFont.truetype(bold,16)
 dr.text((24,20),title,font=ft,fill=forest);dr.text((25,65),'LIVING CIRCUITS  /  visual studies • unapproved',font=f,fill=forest)
 for j,m in enumerate(items):
  x=24+j%cols*tilew;y=95+j//cols*tileh; dr.rounded_rectangle((x+3,y+3,x+tilew-9,y+tileh-10),radius=14,fill='#FFFFFF',outline='#E7E0D7',width=1)
  a=Image.open(root/m['preview']).convert('RGBA');a.thumbnail((tilew-32,tileh-65),Image.Resampling.LANCZOS);canvas.paste(a,(x+(tilew-a.width)//2,y+10+(tileh-65-a.height)//2),a)
  dr.text((x+13,y+tileh-46),m['id']+'  '+m['name'].replace('_',' '),font=fs,fill=forest)
  dr.text((x+13,y+tileh-26),m['variant'],font=f,fill='#65736A')
 canvas.save(root/'04_contact_sheets'/f'{name}.png')
for cat in ['signature_glyphs','optical_glyph_previews','hero_ribbons','connectors','decorative','functional_icons','textures','composition_kits']:
 items=[m for m in manifest if m['category']==cat];sheet(cat,items,cat.replace('_',' ').title(),3 if cat in ['hero_ribbons','composition_kits'] else 4)
# overview sheet primary asset groups; 48 primary assets plus 6 layouts; 8 L1 and 8 L3 variants separate.
sheet('all_primary_assets',[m for m in manifest if m['variant']=='primary' and m['category']!='composition_kits'],'Living Circuits / 48 master studies',6,260,205)
(root/'asset_manifest.json').write_text(json.dumps(manifest,indent=2))
with (root/'asset_manifest.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=manifest[0].keys());w.writeheader();w.writerows(manifest)
print('manifest',len(manifest),'primary',sum(m['variant']=='primary' and m['category']!='composition_kits' for m in manifest))
