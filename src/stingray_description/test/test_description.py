import math
import shutil
import xml.etree.ElementTree as ET

import pytest
import xacro
import yaml
from ament_index_python.packages import get_package_share_path

DEMO = get_package_share_path("stingray_description") / "fixtures/demo"


def expand(profile):
    return ET.fromstring(xacro.process_file(str(profile / "robot.urdf.xacro")).toxml())


def vector(element, key):
    values = tuple(map(float, element.get(key).split()))
    assert len(values) == 3 and all(map(math.isfinite, values))
    return values


def axes(origin):
    r, p, y = vector(origin, "rpy")
    cr, cp, cy = map(math.cos, (r, p, y))
    sr, sp, sy = map(math.sin, (r, p, y))
    return [
        (cy * cp, sy * cp, -sp),
        (cy * sp * sr - sy * cr, sy * sp * sr + cy * cr, cp * sr),
        (cy * sp * cr + sy * sr, sy * sp * cr - cy * sr, cp * cr),
    ]


def test_demo():
    robot = expand(DEMO)
    links = [e.get("name") for e in robot.findall("link")]
    joints = robot.findall("joint")
    assert len(set(links)) == len(links) == 14
    assert len({j.get("name") for j in joints}) == len(joints) == 13
    parents = {}
    origins = {}
    for joint in joints:
        assert joint.get("type") == "fixed"
        child = joint.find("child").get("link")
        assert child in links and child not in parents
        parents[child] = joint.find("parent").get("link")
        origins[child] = joint.find("origin")
    assert set(links) - parents.keys() == {"base_link"}
    for link in links:
        seen = set()
        while link != "base_link":
            assert link not in seen
            seen.add(link)
            link = parents[link]
    base = origins["base_link_fur"]
    assert parents["base_link_fur"] == "base_link"
    assert vector(base, "xyz") == (0, 0, 0)
    for actual, expected in zip(axes(base), [(1, 0, 0), (0, 0, 1), (0, -1, 0)], strict=True):
        assert actual == pytest.approx(expected, abs=1e-9)
    assert vector(robot.find(".//box"), "size") == (1.2, 0.26, 0.56)
    motors = yaml.safe_load((DEMO / "thrusters.yaml").read_text())["thrusters"]
    sensors = yaml.safe_load((DEMO / "sensors.yaml").read_text())["sensors"]
    for name, data in (motors | sensors).items():
        frame = data.get("frame", name + "_link")
        assert parents[frame] == data["parent"]
        assert vector(origins[frame], "xyz") == tuple(data["position"])
        assert vector(origins[frame], "rpy") == tuple(data["rpy"])
    a = math.sqrt(0.5)
    directions = (
        [(a, 0, -a), (a, 0, a), (a, 0, a), (a, 0, -a)] + [(0, 1, 0)] * 4 + [(0, 0, 1), (0, 0, -1)]
    )
    for i, expected in enumerate(directions, 1):
        assert axes(origins[f"thruster_{i:02}_link"])[0] == pytest.approx(expected, abs=1e-6)


@pytest.mark.parametrize("value", [None, [0, None, 0], [0, 0], [0, 0, math.inf]])
def test_invalid_pose(tmp_path, value):
    profile = tmp_path / "demo"
    shutil.copytree(DEMO, profile)
    path = profile / "thrusters.yaml"
    data = yaml.safe_load(path.read_text())
    data["thrusters"]["thruster_03"]["position"] = value
    path.write_text(yaml.safe_dump(data))
    with pytest.raises(xacro.XacroException, match=r"thrusters\.yaml thruster_03\.position"):
        expand(profile)
