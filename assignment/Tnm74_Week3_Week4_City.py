import maya.cmds as cmds

# ---------------------------------------------------------------------------
# Scene Data
# ---------------------------------------------------------------------------

SCENE_DATA = [
    {
        "type": "building",
        "name": "office_tower",
        "position": (-10, 0, 5),
        "width": 5,
        "height": 12,
        "depth": 5,
    },
    {
        "type": "tree",
        "name": "oak_tree_01",
        "position": (4, 0, -3),
        "trunk_height": 3,
        "canopy_radius": 2.5,
    },
    {
        "type": "pole",
        "name": "pole",
        "position": (8, 0, 0),
        "pole_height": 6,
        "pole_radius": 2,
    },
    {
        "type": "building",
        "name": "post_office",
        "position": (2, 0, -5),
        "width": 8,
        "height": 2,
        "depth": 2,
    },
    {
        "type": "building",
        "name": "wizard_tower",
        "position": (0, 0, 0),
        "width": 3,
        "height": 17,
        "depth": 3,
    },
    {
        "type": "building",
        "name": "train_station",
        "position": (6, 0, -5),
        "width": 4,
        "height": 2,
        "depth": 2.5,
    },
    {
        "type": "building",
        "name": "storage",
        "position": (2, 0, 0),
        "width": 6,
        "height": 4,
        "depth": 6,
    },
    {
        "type": "building",
        "name": "trading_post",
        "position": (8, 0, 2),
        "width": 5,
        "height": 2,
        "depth": 5,
    },
    {
        "type": "building",
        "name": "stable",
        "position": (10, 0, 10),
        "width": 3,
        "height": 4,
        "depth": 5,
    },
    {
        "type": "building",
        "name": "saloon",
        "position": (1, 0, 4),
        "width": 7,
        "height": 2,
        "depth": 3,
    },
]


# ---------------------------------------------------------------------------
# Builder Functions
# ---------------------------------------------------------------------------

def create_building(data):
    """Create a building element from a data dictionary."""

    building_name = data.get("name", "building")
    building_position = data.get("position", (0.0, 0.0, 0.0))
    building_width = data.get("width", 1.0)
    building_height = data.get("height", 1.0)
    building_depth = data.get("depth", 1.0)

    building = cmds.polyCube(
        name=building_name,
        width=building_width,
        height=building_height,
        depth=building_depth
    )[0]

    cmds.move(
        building_position[0],
        building_height / 2.0,
        building_position[2],
        building
    )

    return building


def create_tree(data):
    """Create a tree element from a data dictionary."""

    tree_name = data.get("name", "tree")
    tree_position = data.get("position", (5, 0, 4))
    trunk_height = data.get("trunk_height", 3)
    canopy_radius = data.get("canopy_radius", 2)

    # Create trunk
    trunk = cmds.polyCylinder(
        name=tree_name + "_trunk",
        radius=0.5,
        height=trunk_height
    )[0]

    # Move trunk
    cmds.move(
        tree_position[0],
        trunk_height / 2.0,
        tree_position[2],
        trunk
    )

    # Create canopy
    canopy = cmds.polySphere(
        name=tree_name + "_canopy",
        radius=canopy_radius
    )[0]

    # Move canopy
    cmds.move(
        tree_position[0],
        trunk_height + canopy_radius,
        tree_position[2],
        canopy
    )

    # Group tree
    tree = cmds.group(
        trunk,
        canopy,
        name=tree_name
    )

    return tree


def create_pole(data):
    """Create a lamp post element from a data dictionary."""

    pole_name = data.get("name", "pole")
    pole_position = data.get("position", (0.0, 0.0, 0.0))
    pole_height = data.get("pole_height", 1.0)
    pole_radius = data.get("pole_radius", 1.0)

    pole = cmds.polyCylinder(
        name=pole_name,
        radius=pole_radius,
        height=pole_height
    )[0]

    cmds.move(
        pole_position[0],
        pole_height / 2.0,
        pole_position[2],
        pole
    )

    return pole


# ---------------------------------------------------------------------------
# Dispatcher
# ---------------------------------------------------------------------------

BUILDERS = {
    "building": create_building,
    "tree": create_tree,
    "pole": create_pole,
}


def create_element(data):
    """Create a single scene element by dispatching to the correct builder."""

    element_type = data.get("type")
    builder = BUILDERS.get(element_type)

    if builder is None:
        print("Unknown type:", element_type)
        return None

    return builder(data)


def build_scene(scene_data):
    """Build the entire scene by iterating over a list of element dicts."""

    results = []

    for data in scene_data:
        created_object = create_element(data)

        if created_object is not None:
            results.append(created_object)

    return results


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":

    cmds.file(new=True, force=True)

    # Create ground plane
    cmds.polyPlane(
        name="ground",
        width=60,
        height=60,
        subdivisionsX=1,
        subdivisionsY=1
    )

    # Build scene
    created_objects = build_scene(SCENE_DATA)

    cmds.viewFit(allObjects=True)

    print("Data-driven scene built successfully!")