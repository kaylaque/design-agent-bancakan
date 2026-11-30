#!/usr/bin/env python3
"""Deterministic swept-mesh engine and staged calibration renders for Living Circuits.

Run inside Blender:
  blender -b -P scripts/gen/blender_ribbons.py -- --out assets/3d/candidates --stage gray --resolution 480

Stages are deliberately separate: gray geometry first; materials, lighting, transparency and poster
composition only after the geometry checkpoint is approved. Existing source scenes are never overwritten.
"""
from __future__ import annotations
import argparse
import json
import math
import sys
from pathlib import Path

Vec = tuple[float, float, float]


def add(a: Vec, b: Vec) -> Vec: return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def sub(a: Vec, b: Vec) -> Vec: return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def mul(a: Vec, s: float) -> Vec: return (a[0]*s, a[1]*s, a[2]*s)
def dot(a: Vec,b: Vec)->float: return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a: Vec,b: Vec)->Vec: return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def norm(a: Vec)->float: return math.sqrt(dot(a,a))
def unit(a: Vec)->Vec:
    n=norm(a)
    if n<1e-10: raise ValueError('degenerate centerline tangent')
    return mul(a,1/n)
def rotate(v: Vec, axis: Vec, angle: float)->Vec:
    axis=unit(axis); c=math.cos(angle); s=math.sin(angle)
    return add(add(mul(v,c),mul(cross(axis,v),s)),mul(axis,dot(axis,v)*(1-c)))


def catmull_rom(points: list[Vec], samples: int = 24, closed: bool = False) -> list[Vec]:
    if len(points)<3: raise ValueError('Catmull-Rom requires at least 3 control points')
    src=points if closed else [points[0],*points,points[-1]]
    out=[]; segs=len(points) if closed else len(points)-1
    for i in range(segs):
        p0,p1,p2,p3=(src[(i-1)%len(src)],src[i%len(src)],src[(i+1)%len(src)],src[(i+2)%len(src)]) if closed else (src[i],src[i+1],src[i+2],src[i+3])
        for j in range(samples):
            t=j/samples; t2=t*t; t3=t2*t
            out.append(tuple(0.5*(2*p1[k]+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t2+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t3) for k in range(3)))
    if not closed: out.append(points[-1])
    return out


def resample_by_arc_length(points: list[Vec], count: int, closed: bool = False) -> list[Vec]:
    if count<2 or len(points)<2: raise ValueError('resampling requires at least two points and count >= 2')
    src=points
    if closed:
        src=points[:-1] if norm(sub(points[-1],points[0]))<1e-9 else points
        src=src+[src[0]]
    cumulative=[0.0]
    for a,b in zip(src,src[1:]): cumulative.append(cumulative[-1]+norm(sub(b,a)))
    total=cumulative[-1]
    if total<=1e-10: raise ValueError('zero-length centerline')
    targets=[total*i/count for i in range(count)] if closed else [total*i/(count-1) for i in range(count)]
    out=[]; seg=0
    for target in targets:
        while seg<len(cumulative)-2 and cumulative[seg+1]<target: seg+=1
        span=cumulative[seg+1]-cumulative[seg]
        t=0 if span<=1e-10 else (target-cumulative[seg])/span
        out.append(tuple(src[seg][k]+(src[seg+1][k]-src[seg][k])*t for k in range(3)))
    return out


def rotation_minimizing_frames(points: list[Vec], closed: bool = False) -> list[tuple[Vec,Vec,Vec]]:
    if len(points)<2: raise ValueError('frames need at least two centerline samples')
    tangents=[]
    for i in range(len(points)):
        if closed:
            tangents.append(unit(sub(points[(i+1)%len(points)],points[(i-1)%len(points)])))
        else:
            tangents.append(unit(sub(points[min(i+1,len(points)-1)],points[max(i-1,0)])))
    ref=(0.0,0.0,1.0) if abs(tangents[0][2])<0.92 else (0.0,1.0,0.0)
    normal=unit(cross(tangents[0],ref)); frames=[]
    for i,t in enumerate(tangents):
        if i:
            prev=tangents[i-1]; axis=cross(prev,t); axis_len=norm(axis); c=max(-1,min(1,dot(prev,t)))
            if axis_len>1e-10: normal=rotate(normal,mul(axis,1/axis_len),math.atan2(axis_len,c))
            normal=unit(sub(normal,mul(t,dot(normal,t))))
        binormal=unit(cross(t,normal)); frames.append((t,normal,binormal))
    if closed:
        t0,n0,_=frames[0]; tn,nn,_=frames[-1]
        axis=cross(tn,t0); axis_len=norm(axis); c=max(-1,min(1,dot(tn,t0)))
        closure=rotate(nn,mul(axis,1/axis_len),math.atan2(axis_len,c)) if axis_len>1e-10 else nn
        total=sum(norm(sub(points[(i+1)%len(points)],points[i])) for i in range(len(points)))
        error=math.atan2(dot(cross(closure,n0),t0),dot(closure,n0))
        distance=0.0; corrected=[]
        for i,(t,n,_) in enumerate(frames):
            if i: distance+=norm(sub(points[i],points[i-1]))
            n=rotate(n,t,error*distance/total)
            corrected.append((t,n,unit(cross(t,n))))
        frames=corrected
    return frames


def profile_value(value, u: float) -> float:
    if isinstance(value, (int, float)): return float(value)
    pos=u*(len(value)-1); i=min(int(pos),len(value)-2); t=pos-i
    return value[i]*(1-t)+value[i+1]*t


def sweep_mesh(points: list[Vec], width, thickness, sides: int=16, twist: float=0.0, closed: bool=False, cross_section=None):
    if sides<3: raise ValueError('sweep requires at least three cross-section points')
    samples=resample_by_arc_length(points,len(points),closed)
    frames=rotation_minimizing_frames(samples,closed)
    lengths=[0.0]
    for a,b in zip(samples,samples[1:]): lengths.append(lengths[-1]+norm(sub(b,a)))
    total=lengths[-1]+(norm(sub(samples[0],samples[-1])) if closed else 0.0)
    if total<=1e-10: raise ValueError('zero-length sweep')
    profile=cross_section or [(math.cos(2*math.pi*j/sides),math.sin(2*math.pi*j/sides)) for j in range(sides)]
    sides=len(profile); stations=[]
    for i,(center,(t,n,b)) in enumerate(zip(samples,frames)):
        u=lengths[i]/total
        angle=twist*math.sin(2*math.pi*u) if closed else twist*u
        n=rotate(n,t,angle); b=rotate(b,t,angle)
        stations.append((center,t,n,b,profile_value(width,u),profile_value(thickness,u),u))
    if not closed:
        start=stations[0]; end=stations[-1]
        cap_angles=(0.04,0.30,0.65,1.10)
        leading=[]
        for phi in cap_angles:
            scale=math.sin(phi); offset=mul(start[1],-start[4]*0.5*math.cos(phi))
            leading.append((add(start[0],offset),*start[1:4],start[4]*scale,start[5]*scale,0.0))
        trailing=[]
        for phi in reversed(cap_angles):
            scale=math.sin(phi); offset=mul(end[1],end[4]*0.5*math.cos(phi))
            trailing.append((add(end[0],offset),*end[1:4],end[4]*scale,end[5]*scale,1.0))
        stations=leading+stations+trailing
    verts=[]
    for center,t,n,b,w,h,u in stations:
        for px,py in profile: verts.append(add(center,add(mul(n,px*w/2),mul(b,py*h/2))))
    rows=len(stations); faces=[]; uvs=[]; links=rows if closed else rows-1
    for i in range(links):
        ni=(i+1)%rows; u0=stations[i][6]; u1=stations[ni][6] if ni>i else 1.0
        for j in range(sides):
            nj=(j+1)%sides; v0=j/sides; v1=(j+1)/sides
            faces.append((i*sides+j,i*sides+nj,ni*sides+nj,ni*sides+j))
            uvs.append(((u0,v0),(u0,v1),(u1,v1),(u1,v0)))
    if not closed:
        faces.extend([tuple(reversed(range(sides))),tuple((rows-1)*sides+j for j in range(sides))])
        uvs.extend([tuple((0.0,0.5) for _ in range(sides)),tuple((1.0,0.5) for _ in range(sides))])
    return verts,faces,uvs




def master_paths(name: str) -> list[tuple[list[Vec],bool,object]]:
    n=240
    if name=='infinity-twist':
        pts=[]
        for i in range(n):
            t=2*math.pi*i/n; d=1+math.sin(t)**2
            pts.append((2.35*math.cos(t)/d,2.35*math.sin(t)*math.cos(t)/d,0.58*math.sin(t)))
        return [(pts,True,0.78)]
    if name=='photonic-bloom':
        paths=[]
        petals=8
        for k in range(petals):
            a=2*math.pi*k/petals; cx,cy=1.18*math.cos(a),1.18*math.sin(a)
            pts=[]
            for i in range(96):
                q=2*math.pi*i/96
                radial=0.62*math.cos(q); tangential=0.40*math.sin(q)
                pts.append((cx+radial*math.cos(a)-tangential*math.sin(a),
                            cy+radial*math.sin(a)+tangential*math.cos(a),
                            0.035*math.sin(q*2+a)))
            paths.append((pts,True,0.22))
        hub=[(0.34*math.cos(2*math.pi*i/96),0.34*math.sin(2*math.pi*i/96),0) for i in range(96)]
        paths.append((hub,True,0.16))
        return paths
    if name=='resonator':
        pts=[(1.8*math.cos(2*math.pi*i/n),1.8*math.sin(2*math.pi*i/n),0) for i in range(n)]
        return [(pts,True,1.5)]
    if name=='waveguide':
        controls=[(-3,-1.4,0),(-2.5,-1.4,0),(-1.9,-1.36,0),(-1.2,-1.08,0),(-.55,-.48,0),(0,0,0),(.55,.48,0),(1.2,1.08,0),(1.9,1.36,0),(2.5,1.4,0),(3,1.4,0)]
        return [(catmull_rom(controls,32),False,(0.46,0.52,0.46))]
    if name=='coupled-rings':
        paths=[]
        for cx in (-1.02,1.02):
            pts=[(cx+0.78*math.cos(2*math.pi*i/n),0.78*math.sin(2*math.pi*i/n),0) for i in range(n)]
            paths.append((pts,True,0.28))
        return paths
    if name=='splitter':
        trunk=catmull_rom([(0,-2.65,0),(0,-1.8,0),(0,-1.0,0),(0,-.40,0)],32)
        left=catmull_rom([(-.24,.34,0),(-.48,.68,0),(-.95,1.28,0),(-1.8,2.35,0)],32)
        right=catmull_rom([(.24,.34,0),(.48,.68,0),(.95,1.28,0),(1.8,2.35,0)],32)
        return [(trunk,False,(0.48,0.52,0.46)),(left,False,(0.46,0.52,0.72)),(right,False,(0.46,0.52,0.72))]
    raise ValueError(f'unknown master geometry: {name}')


def master_spec(name: str) -> dict:
    specs={
        'infinity-twist': {'construction':'periodic lemniscate centerline','formula':'x=2.35cos(t)/(1+sin²(t)); y=2.35sin(t)cos(t)/(1+sin²(t)); z=0.58sin(t)','width':0.78,'closed':True,'localTwistAmplitudeRadians':0.26},
        'photonic-bloom': {'construction':'8 closed elliptical petal loops around a closed hub resonator','petals':8,'petalCenterRadius':1.18,'petalRadialRadius':0.62,'petalTangentialRadius':0.40,'hubRadius':0.34,'closed':True},
        'resonator': {'construction':'single circular ring resonator','centerlineRadius':1.8,'width':1.5,'closed':True},
        'waveguide': {'construction':'smoothed S-coupler Catmull-Rom path','controls':[[-3,-1.4,0],[-2.5,-1.4,0],[-1.9,-1.36,0],[-1.2,-1.08,0],[-.55,-.48,0],[0,0,0],[.55,.48,0],[1.2,1.08,0],[1.9,1.36,0],[2.5,1.4,0],[3,1.4,0]],'widthProfile':[0.46,0.52,0.46],'endCaps':'rounded'},
        'coupled-rings': {'construction':'two distinct coplanar ring resonators with an air gap','centerlineRadius':0.78,'centers':[[-1.02,0,0],[1.02,0,0]],'width':0.28,'nominalGap':0.20,'closed':True},
        'splitter': {'construction':'three tapered waveguide arms and central ellipsoidal hub joined by exact boolean union','trunkWidthProfile':[0.48,0.52,0.46],'branchWidthProfile':[0.46,0.52,0.72],'roundedEndCaps':True,'junction':'watertight exact union'},
    }
    return specs[name]

PRESETS={
 'satin-optical-acrylic': {'roughness':.14,'metallic':.08,'transmission':.04,'ior':1.46,'subsurface':0.0,'coat':.34,'coatRoughness':.14},
 'translucent-silicone': {'roughness':.58,'metallic':0,'transmission':.35,'ior':1.40,'subsurface':.18,'coat':.02,'coatRoughness':.42},
 'dichroic-glass': {'roughness':.08,'metallic':.20,'transmission':.68,'ior':1.52,'subsurface':0.0,'coat':.18,'coatRoughness':.12},
}


def create_scene(name: str, out: Path, resolution: int, stage: str, revision: str='rev01') -> dict:
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    stem=f'{name}-{revision}'
    png=out/f'{stem}-gray.png'; blend=out/f'{stem}.blend'; spec_path=out/f'{stem}.spec.json'
    for path in (png,blend,spec_path):
        if path.exists(): raise FileExistsError(f'refusing to overwrite {path}')
    material=bpy.data.materials.new('LC / Geometry Gray'); material.diffuse_color=(.42,.45,.48,1)
    principled=next(n for n in material.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    principled.inputs['Base Color'].default_value=(.42,.45,.48,1); principled.inputs['Roughness'].default_value=.3
    meshes=[]
    for idx,(path,closed,width) in enumerate(master_paths(name)):
        pts=resample_by_arc_length(path,max(160,len(path)),closed)
        thickness=tuple(v*.30 for v in width) if isinstance(width,(tuple,list)) else width*.30
        vertices,faces,uvs=sweep_mesh(pts,width,thickness,24,twist=(.26 if name=='infinity-twist' else 0),closed=closed)
        mesh=bpy.data.meshes.new(f'{name}-{idx:02d}-mesh'); mesh.from_pydata(vertices,[],faces); mesh.update()
        layer=mesh.uv_layers.new(name='RibbonUV')
        for poly,uvface in zip(mesh.polygons,uvs):
            poly.use_smooth=True
            for li,uv in zip(poly.loop_indices,uvface): layer.data[li].uv=uv
        obj=bpy.data.objects.new(f'{name}-{idx:02d}',mesh); scene.collection.objects.link(obj); obj.data.materials.append(material); meshes.append(obj)
    if name=='splitter':
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=1,location=(0,0,0))
        hub=bpy.context.object; hub.name='splitter-hub'; hub.scale=(.56,.56,.20); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); hub.data.materials.append(material); meshes.append(hub)
        base=meshes[0]
        for cutter in meshes[1:]:
            modifier=base.modifiers.new('Photonic junction union','BOOLEAN'); modifier.operation='UNION'; modifier.solver='EXACT'; modifier.object=cutter
            bpy.context.view_layer.objects.active=base
            bpy.ops.object.modifier_apply(modifier=modifier.name)
            bpy.data.objects.remove(cutter,do_unlink=True)
        meshes=[base]; base.name='splitter-unified-junction'
        base.data.validate(verbose=True,clean_customdata=False); base.data.update()
        if not base.data.polygons: raise RuntimeError('splitter boolean produced an empty mesh')
    cam_data=bpy.data.cameras.new('LC Camera'); cam_data.type='ORTHO'; cam_data.ortho_scale=7.8
    cam=bpy.data.objects.new('LC Camera',cam_data); cam.location=(0,0,12); scene.collection.objects.link(cam); scene.camera=cam
    for name_light,loc,power,size in [('key',(4,-4,7),900,5),('fill',(-5,1,5),500,6),('rim',(0,5,4),700,4)]:
        data=bpy.data.lights.new(name_light,'AREA'); data.energy=power; data.shape='DISK'; data.size=size
        light=bpy.data.objects.new(name_light,data); light.location=loc
        direction=__import__('mathutils').Vector((0,0,0))-light.location; light.rotation_euler=direction.to_track_quat('-Z','Y').to_euler(); scene.collection.objects.link(light)
    scene.render.engine='CYCLES'; scene.cycles.samples=16
    scene.render.resolution_x=scene.render.resolution_y=resolution; scene.render.resolution_percentage=100
    scene.render.film_transparent=True; scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGBA'
    scene.render.filepath=str(png); scene.view_settings.view_transform='AgX'
    bpy.ops.render.render(write_still=True)
    if not png.is_file() or png.stat().st_size==0: raise RuntimeError(f'render artifact missing or empty: {png}')
    bpy.ops.wm.save_as_mainfile(filepath=str(blend))
    if not blend.is_file() or blend.stat().st_size==0: raise RuntimeError(f'scene artifact missing or empty: {blend}')
    widths=[entry[2] for entry in master_paths(name)]
    spec={'assetId':name,'revision':revision,'stage':stage,'generatorScript':'scripts/gen/blender_ribbons.py',
          'generatorVersion':'swept-mesh-v2','deterministic':True,'geometry':master_spec(name),'widths':widths,
          'thickness':'0.30 * width','crossSection':'rounded elliptical sweep','rotationMinimizingFrames':True,
          'closedLoopFrameCorrection':True,'closedLoopTwist':'sinusoidal periodic offset',
          'arcLengthUV':'RibbonUV.u with explicit wrap at closed seam','materialPreset':None,'resolution':resolution}
    spec_path.write_text(json.dumps(spec,indent=2)+'\n')
    return {'assetId':name,'png':str(png),'blend':str(blend),'spec':str(spec_path)}

def hex_to_linear_rgba(hex_color: str) -> tuple[float,float,float,float]:
    raw=hex_color.lstrip('#')
    if len(raw)!=6: raise ValueError(f'expected six-digit hex color, got {hex_color!r}')
    channels=[int(raw[i:i+2],16)/255 for i in (0,2,4)]
    linear=[v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in channels]
    return (linear[0],linear[1],linear[2],1.0)


def brand_ramp_stops() -> list[tuple[float,str,str]]:
    root=Path(__file__).resolve().parents[2]
    tokens=json.loads((root/'brand/tokens.json').read_text())['primitive']
    palette=[('blue',0.0),('purple',0.25),('coral',0.5),('lime',0.75),('blue',1.0)]
    return [(position,name,tokens[name]['value']) for name,position in palette]


def make_material(preset: str):
    import bpy
    if preset not in PRESETS: raise ValueError(f'unknown material preset: {preset}')
    mat=bpy.data.materials.new(f'LC / {preset}'); nodes=mat.node_tree.nodes; nodes.clear()
    output=nodes.new('ShaderNodeOutputMaterial')
    shader=nodes.new('ShaderNodeBsdfPrincipled')
    shader.label=preset
    settings=PRESETS[preset]
    for name in ('Roughness','Metallic','Transmission Weight','IOR'):
        input_name='Transmission Weight' if name=='Transmission Weight' else name
        if input_name not in shader.inputs: raise RuntimeError(f'Principled BSDF lacks required socket {input_name}')
        shader.inputs[input_name].default_value=settings['transmission' if name=='Transmission Weight' else name.lower()]
    shader.inputs['Subsurface Weight'].default_value=settings['subsurface']
    shader.inputs['Coat Weight'].default_value=settings['coat']
    shader.inputs['Coat Roughness'].default_value=settings['coatRoughness']
    if preset=='dichroic-glass':
        shader.inputs['Thin Film Thickness'].default_value=430.0
        shader.inputs['Thin Film IOR'].default_value=1.33
    uv_map=nodes.new('ShaderNodeUVMap'); uv_map.uv_map='RibbonUV'
    separate=nodes.new('ShaderNodeSeparateXYZ')
    ramp_node=nodes.new('ShaderNodeValToRGB')
    elements=ramp_node.color_ramp.elements
    elements[0].position=0.0; elements[1].position=1.0
    stops=brand_ramp_stops()
    elements[0].color=hex_to_linear_rgba(stops[0][2])
    elements[1].color=hex_to_linear_rgba(stops[-1][2])
    for position,_,color in stops[1:-1]:
        ramp_node.color_ramp.elements.new(position).color=hex_to_linear_rgba(color)
    links=mat.node_tree.links
    links.new(uv_map.outputs['UV'],separate.inputs['Vector'])
    links.new(separate.outputs['X'],ramp_node.inputs['Fac'])
    links.new(ramp_node.outputs['Color'],shader.inputs['Base Color'])
    links.new(shader.outputs['BSDF'],output.inputs['Surface'])
    return mat


def render_material_comparisons(name: str, out: Path, source_dir: Path, revision: str, resolution: int, material_set: str='mat01') -> dict:
    import bpy
    from struct import unpack
    source=source_dir/f'{name}-{revision}.blend'
    if not source.is_file(): raise FileNotFoundError(f'approved source scene not found: {source}')
    presets=list(PRESETS)
    outputs={preset:out/f'{name}-{revision}-material-{material_set}-{preset}.png' for preset in presets}
    spec_path=out/f'{name}-{revision}-materials-{material_set}.spec.json'
    for path in [*outputs.values(),spec_path]:
        if path.exists(): raise FileExistsError(f'refusing to overwrite {path}')
    bpy.ops.wm.open_mainfile(filepath=str(source.resolve()))
    scene=bpy.context.scene
    scene.render.resolution_x=scene.render.resolution_y=resolution
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGBA'
    variants=[]
    ramp=brand_ramp_stops()
    for preset,path in outputs.items():
        material=make_material(preset)
        meshes=[obj for obj in scene.objects if obj.type=='MESH']
        if not meshes: raise RuntimeError(f'no mesh objects in source scene {source}')
        for obj in meshes:
            if obj.data.uv_layers.get('RibbonUV') is None:
                raise RuntimeError(f'{obj.name} has no RibbonUV layer; cannot apply longitudinal color')
            obj.data.materials.clear(); obj.data.materials.append(material)
        scene.render.filepath=str(path.resolve())
        bpy.ops.render.render(write_still=True)
        if not path.is_file() or path.stat().st_size==0:
            raise RuntimeError(f'material render missing or empty: {path}')
        header=path.read_bytes()[:29]
        if header[:8]!=b'\x89PNG\r\n\x1a\n':
            raise RuntimeError(f'material output is not PNG: {path}')
        width,height=unpack('>II',header[16:24]); color_type=header[25]
        if (width,height)!=(resolution,resolution) or color_type!=6:
            raise RuntimeError(f'expected {resolution}x{resolution} RGBA PNG, got {width}x{height}, color type {color_type}: {path}')
        variants.append({'preset':preset,'png':str(path),'settings':PRESETS[preset],
                         'thinFilm':{'thicknessNm':430,'ior':1.33} if preset=='dichroic-glass' else None,
                         'uvRamp':'Bancakan moodboard primitive palette','uvLayer':'RibbonUV',
                         'stops':[{'position':pos,'token':token,'hex':color} for pos,token,color in ramp]})
    spec={'assetId':name,'revision':revision,'stage':'materials','materialSet':material_set,'sourceScene':str(source),
          'resolution':resolution,'cameraAndLighting':'unchanged from approved gray source scene',
          'colorManagement':'source scene AgX','variants':variants}
    spec_path.write_text(json.dumps(spec,indent=2)+'\n')
    return {'assetId':name,'sourceScene':str(source),'spec':str(spec_path),
            'renders':{key:str(value) for key,value in outputs.items()}}


LOOKDEV_MATERIALS={
    'infinity-twist':'dichroic-glass',
    'photonic-bloom':'translucent-silicone',
    'resonator':'satin-optical-acrylic',
    'waveguide':'satin-optical-acrylic',
    'coupled-rings':'dichroic-glass',
    'splitter':'satin-optical-acrylic',
}
LOOKDEV_SETUPS={
    'top-balanced':{'camera':'top','lighting':'balanced'},
    'oblique-balanced':{'camera':'oblique','lighting':'balanced'},
    'top-softbox':{'camera':'top','lighting':'softbox'},
    'oblique-softbox':{'camera':'oblique','lighting':'softbox'},
}
STUDIO_LIGHTS={
    'balanced':{
        'key':((4,-4,7),900,5),'fill':((-5,1,5),500,6),'rim':((0,5,4),700,4),
    },
    'softbox':{
        'key':((4,-4,7),1100,7),'fill':((-5,1,5),850,8),'rim':((0,5,4),900,6),
    },
}


def aim_at_origin(obj):
    from mathutils import Vector
    direction=Vector((0,0,0))-obj.location
    obj.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()


def apply_lookdev_camera(scene, camera_rig: str):
    camera=scene.camera
    if camera is None: raise RuntimeError('source scene has no camera')
    if camera_rig=='top':
        camera.location=(0,0,12); camera.data.ortho_scale=7.8
    elif camera_rig=='oblique':
        camera.location=(7,-9,13); camera.data.ortho_scale=8.8
    else:
        raise ValueError(f'unknown camera rig: {camera_rig}')
    aim_at_origin(camera)


def apply_studio_lighting(scene, lighting_rig: str):
    if lighting_rig not in STUDIO_LIGHTS: raise ValueError(f'unknown lighting rig: {lighting_rig}')
    lights={obj.name:obj for obj in scene.objects if obj.type=='LIGHT' and obj.data.type=='AREA'}
    settings=STUDIO_LIGHTS[lighting_rig]
    if set(lights)!=set(settings): raise RuntimeError(f'expected area lights {sorted(settings)}, found {sorted(lights)}')
    for name,(location,energy,size) in settings.items():
        light=lights[name]; light.location=location; light.data.energy=energy; light.data.size=size
        aim_at_origin(light)


def render_lighting_comparisons(name: str, out: Path, source_dir: Path, revision: str,
                                resolution: int, lookdev_set: str='look01') -> dict:
    import bpy
    from struct import unpack
    source=source_dir/f'{name}-{revision}.blend'
    if not source.is_file(): raise FileNotFoundError(f'approved source scene not found: {source}')
    if name not in LOOKDEV_MATERIALS: raise ValueError(f'no contextual material assigned for {name}')
    preset=LOOKDEV_MATERIALS[name]
    outputs={setup:out/f'{name}-{revision}-lookdev-{lookdev_set}-{preset}-{setup}.png'
             for setup in LOOKDEV_SETUPS}
    spec_path=out/f'{name}-{revision}-lookdev-{lookdev_set}.spec.json'
    for path in [*outputs.values(),spec_path]:
        if path.exists(): raise FileExistsError(f'refusing to overwrite {path}')
    bpy.ops.wm.open_mainfile(filepath=str(source.resolve()))
    scene=bpy.context.scene
    meshes=[obj for obj in scene.objects if obj.type=='MESH']
    if not meshes: raise RuntimeError(f'no mesh objects in source scene {source}')
    material=make_material(preset)
    for obj in meshes:
        if obj.data.uv_layers.get('RibbonUV') is None:
            raise RuntimeError(f'{obj.name} has no RibbonUV layer')
        obj.data.materials.clear(); obj.data.materials.append(material)
    scene.render.resolution_x=scene.render.resolution_y=resolution
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGBA'
    variants=[]
    for setup,path in outputs.items():
        config=LOOKDEV_SETUPS[setup]
        apply_lookdev_camera(scene,config['camera'])
        apply_studio_lighting(scene,config['lighting'])
        scene.render.filepath=str(path.resolve())
        bpy.ops.render.render(write_still=True)
        if not path.is_file() or path.stat().st_size==0: raise RuntimeError(f'lookdev render missing or empty: {path}')
        header=path.read_bytes()[:29]
        if header[:8]!=b'\x89PNG\r\n\x1a\n':
            raise RuntimeError(f'lookdev output is not PNG: {path}')
        width,height=unpack('>II',header[16:24])
        if (width,height)!=(resolution,resolution) or header[25]!=6:
            raise RuntimeError(f'expected {resolution}x{resolution} RGBA PNG, got {width}x{height}: {path}')
        variants.append({'setup':setup,'cameraRig':config['camera'],'lightingRig':config['lighting'],'png':str(path)})
    spec={'assetId':name,'revision':revision,'stage':'lighting-camera','lookdevSet':lookdev_set,
          'materialPreset':preset,'sourceScene':str(source),'resolution':resolution,
          'renderSettings':'same Cycles samples and AgX transform as source',
          'rigs':{'balanced':STUDIO_LIGHTS['balanced'],'softbox':STUDIO_LIGHTS['softbox'],
                  'top':{'location':[0,0,12],'orthoScale':7.8},
                  'oblique':{'location':[7,-9,13],'orthoScale':8.8}},
          'renders':variants}
    spec_path.write_text(json.dumps(spec,indent=2)+'\n')
    return {'assetId':name,'materialPreset':preset,'spec':str(spec_path),
            'renders':{key:str(value) for key,value in outputs.items()}}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',default='assets/3d/candidates')
    parser.add_argument('--source-dir',default='assets/3d/candidates')
    parser.add_argument('--stage',choices=['gray','materials','lighting'],default='gray')
    parser.add_argument('--revision',default='rev01')
    parser.add_argument('--resolution',type=int,default=360)
    parser.add_argument('--asset',action='append')
    parser.add_argument('--material-set',default='mat01')
    parser.add_argument('--lookdev-set',default='look01')
    args=parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else None)
    out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    names=args.asset or ['infinity-twist','photonic-bloom','resonator','waveguide','coupled-rings','splitter']
    if args.stage=='gray':
        results=[create_scene(n,out,args.resolution,args.stage,args.revision) for n in names]
    else:
        source_dir=Path(args.source_dir)
        if args.stage=='materials':
            results=[render_material_comparisons(n,out,source_dir,args.revision,args.resolution,args.material_set) for n in names]
        else:
            results=[render_lighting_comparisons(n,out,source_dir,args.revision,args.resolution,args.lookdev_set) for n in names]
    print(json.dumps({'ok':True,'stage':args.stage,'assets':results},indent=2))

if __name__=='__main__':
    try: main()
    except Exception as exc:
        print(f'Blender ribbon stage failed: {exc}',file=sys.stderr); raise SystemExit(1)
