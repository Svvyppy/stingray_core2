"""Launch a Stingray robot profile with ros2_control and optional RViz."""

from pathlib import Path

import xacro
from ament_index_python.packages import get_package_share_path
from launch import LaunchContext, LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def _resolve_profile(robot: str, description: Path, bringup: Path) -> tuple[Path, Path]:
    """Resolve the selected model and its matching controller configuration."""
    if not robot or robot in {'.', '..'} or Path(robot).name != robot:
        raise RuntimeError(f'Invalid robot profile name: {robot!r}')

    model = description / 'robots' / robot / 'robot.urdf.xacro'
    config = bringup / 'config' / robot / 'controllers.yaml'

    # The original two-channel bench has its own URDF and controller list.
    if robot == 'bench2' and not model.exists() and not config.exists():
        model = description / 'urdf' / 'stingray.urdf.xacro'
        config = bringup / 'config' / 'controllers.yaml'
    elif robot == 'demo' and not model.exists():
        model = description / 'fixtures' / 'demo' / 'robot.urdf.xacro'

    if not model.is_file():
        names = {p.parent.name for p in (description / 'robots').glob('*/robot.urdf.xacro')}
        if (description / 'fixtures/demo/robot.urdf.xacro').is_file():
            names.add('demo')
        if (description / 'urdf/stingray.urdf.xacro').is_file():
            names.add('bench2')
        available = ', '.join(sorted(names)) or 'none'
        raise RuntimeError(f'Robot {robot!r}: missing {model}. Installed models: {available}')
    if not config.is_file():
        raise RuntimeError(f'Robot {robot!r}: missing controller configuration: {config}')
    return model, config


def _launch_setup(context: LaunchContext) -> list[Node]:
    """Validate all required files before starting any nodes."""
    robot = LaunchConfiguration('robot').perform(context)
    use_rviz = IfCondition(LaunchConfiguration('use_rviz')).evaluate(context)
    description = get_package_share_path('stingray_description')
    bringup = get_package_share_path('stingray_bringup')
    model, config = _resolve_profile(robot, description, bringup)
    rviz_config = description / 'rviz' / 'description.rviz'
    if use_rviz and not rviz_config.is_file():
        raise RuntimeError(f'Missing RViz configuration: {rviz_config}. Try use_rviz:=false')

    try:
        xml = xacro.process_file(str(model)).toxml()
    except Exception as exc:
        raise RuntimeError(f'Robot {robot!r}: failed to process {model}: {exc}') from exc

    nodes = [
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': ParameterValue(xml, value_type=str)}],
            output='screen',
        ),
        Node(
            package='controller_manager',
            executable='ros2_control_node',
            parameters=[str(config)],
            output='screen',
        ),
    ]

    for controller in ('joint_state_broadcaster', 'thruster_controller'):
        nodes.append(
            Node(
                package='controller_manager',
                executable='spawner',
                arguments=[controller, '--param-file', str(config)],
                output='screen',
            )
        )

    if use_rviz:
        nodes.append(
            Node(
                package='rviz2',
                executable='rviz2',
                arguments=['-d', str(rviz_config)],
                output='screen',
            )
        )
    return nodes


def generate_launch_description() -> LaunchDescription:
    """Declare arguments before resolving the selected profile."""
    return LaunchDescription(
        [
            DeclareLaunchArgument(
                'robot',
                default_value='demo',
                description='Robot profile in stingray_description and stingray_bringup/config.',
            ),
            DeclareLaunchArgument(
                'use_rviz',
                default_value='true',
                choices=['true', 'false'],
                description='Start RViz with the Stingray description configuration.',
            ),
            OpaqueFunction(function=_launch_setup),
        ]
    )
