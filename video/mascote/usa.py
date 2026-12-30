# Traz o KOFI do arquivo KOFI.blend para qualquer cena. Uso: K=Kofi(); K.pose(lado=10,**emocao)
import bpy, os, sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import kofi_rig
class Kofi:
    def __init__(s):
        antes=set(bpy.data.objects)
        with bpy.data.libraries.load(D+'/KOFI.blend',link=False) as (de,para): para.collections=['KOFI']
        bpy.context.scene.collection.children.link(para.collections[0]); s.rig=next(o for o in bpy.data.objects if o not in antes and o.type=='ARMATURE')
        s.rig.animation_data_clear() if s.rig.animation_data and not s.rig.animation_data.drivers else None
    def pose(s,**k): kofi_rig.pose(s.rig,**k); bpy.context.view_layer.update()
