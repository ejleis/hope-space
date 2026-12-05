SPECIES = ["rose", "sunflower", "tulip", "lavender", "bluebell"]
STAGES = 4


def plant_name(key, stage):
    return "plant%s_%d.png" % (key, stage)


def plant_files():
    return [plant_name(k, s) for k in SPECIES for s in range(STAGES)]
