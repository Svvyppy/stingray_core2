"""Check installed mock profiles without starting DDS or RViz."""

import xml.etree.ElementTree as ET

from ament_index_python.packages import get_package_share_path
import pytest
import xacro
import yaml


@pytest.mark.parametrize('profile, count', [('bench2', 2), ('demo', 10)])
def test_mock_interfaces(profile, count):
    """Match controller order to the URDF and mock hardware."""
    description = get_package_share_path('stingray_description')
    bringup = get_package_share_path('stingray_bringup')
    model = description / 'robots' / profile / 'robot.urdf.xacro'
    config = bringup / 'config' / profile / 'controllers.yaml'
    params = yaml.safe_load(config.read_text())['thruster_controller']['ros__parameters']
    xml = xacro.process_file(str(model), mappings={'mock_control': 'true'}).toxml()
    robot = ET.fromstring(xml)
    assert robot.findtext('ros2_control/hardware/plugin') == 'mock_components/GenericSystem'
    channels = robot.findall('ros2_control/joint')
    names = [joint.attrib['name'] for joint in channels]
    assert len(set(names)) == len(names) == count
    assert names == params['joints']
    assert params['interface_name'] == 'thrust'
    for channel in channels:
        name = channel.attrib['name']
        assert robot.find(f"joint[@name='{name}'][@type='continuous']") is not None
        for tag in ('command_interface', 'state_interface'):
            assert channel.find(f"{tag}[@name='thrust']") is not None
        position = channel.find("state_interface[@name='position']")
        assert position is not None
        assert position.findtext("param[@name='initial_value']") == '0.0'
