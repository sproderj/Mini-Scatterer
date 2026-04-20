import bpy
import random
from mathutils import Vector

def scatter_with_logic(count, area_size, min_dist):
    source_objs = bpy.context.selected_objects
    if not source_objs:
        print("Hiba: Jelölj ki forrás objektumokat!")
        return

    col_name = "Procedural_Layout"
    if col_name not in bpy.data.collections:
        scatter_col = bpy.data.collections.new(col_name)
        bpy.context.scene.collection.children.link(scatter_col)
    else:
        scatter_col = bpy.data.collections[col_name]

    placed_positions = [] 
    attempts = 0
    max_attempts = count * 5 
    placed_count = 0

    while placed_count < count and attempts < max_attempts:
        attempts += 1
        
        x = random.uniform(-area_size, area_size)
        y = random.uniform(-area_size, area_size)
        new_pos = Vector((x, y, 0))

        is_safe = True
        for pos in placed_positions:
            if (new_pos - pos).length < min_dist:
                is_safe = False
                break
        
        if not is_safe:
            continue 

        base_obj = random.choice(source_objs)
        new_obj = bpy.data.objects.new(name="Instance", object_data=base_obj.data)
        scatter_col.objects.link(new_obj)

        new_obj.location = new_pos
        new_obj.rotation_euler[2] = random.uniform(0, 6.28)
        s = random.uniform(0.7, 1.3)
        new_obj.scale = (s, s, s)

        placed_positions.append(new_pos)
        placed_count += 1

scatter_with_logic(count=100, area_size=20, min_dist=3.5)