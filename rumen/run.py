import mujoco

with open("ball.xml", "r", encoding="utf-8") as f:
    world_xml = f.read()#直接把相关内容读取出来

#print(world_xml)

model = mujoco.MjModel.from_xml_string(world_xml, {})
data = mujoco.MjData(model)

print(model.geom('green_sphere').rgba)
print()